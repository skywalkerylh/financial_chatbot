from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import List, Optional, Dict, Any
import uuid
from services.agent import get_response_from_agent
from vertexai import agent_engines
from dotenv import load_dotenv
import os



router = APIRouter()

sessions: Dict[str, List[Dict[str, Any]]] = {}

# Input
class ChatRequest(BaseModel):
    session_id: Optional[str] = None
    message: str
    history: Optional[List[Dict[str, Any]]] = None

# Output
class ChatResponse(BaseModel):
    session_id: Optional[str] = None
    responses: List[dict]
    history: List[Dict[str, Any]]

@router.get("/")
async def root():
    return {"message": "welcome to agent api"}

@router.post("/get-response", response_model=ChatResponse)
async def get_response(request: ChatRequest):
    
    try:
        responses = await get_response_from_agent(request.message, request.history)
        return {"responses": responses}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    """多輪對話 API endpoint
    
    - 如果提供 session_id，會延續該會話的歷史記錄
    - 如果不提供 session_id，會創建新的會話
    - history 參數可選，如果提供會覆蓋現有歷史
    """
    

    load_dotenv()

    USER_ID = "default_user"
    REMOTE_APP = agent_engines.get(os.getenv("AGENT_ENGINE_RESOURCE_NAME"))
    # 處理 session_id
    if request.session_id:
        session_id = request.session_id
    else:
        session_id = REMOTE_APP.create_session(user_id=USER_ID)["id"]
    
    # 初始化或獲取歷史記錄
    if request.history is not None:
        # 使用請求中提供的歷史
        sessions[session_id] = request.history.copy()
    elif session_id not in sessions:
        # 創建新會話
        sessions[session_id] = []
    
    # 將用戶消息加入歷史
    sessions[session_id].append({
        "role": "user",
        "content": request.message
    })
    
    # 獲取 AI 回應
    try:
        responses = await get_response_from_agent(
            user_id = USER_ID, 
            session_id=session_id,
            message=request.message
        )
        # 將 AI 回應加入歷史
        sessions[session_id].extend(responses)
        
        return ChatResponse(
            session_id=session_id,
            responses=responses,
            history=sessions[session_id]
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/history/{session_id}")
async def get_history(session_id: str):
    """獲取指定會話的歷史記錄"""
    if session_id not in sessions:
        raise HTTPException(status_code=404, detail="Session not found")
    
    return {
        "session_id": session_id,
        "history": sessions[session_id]
    }


@router.delete("/history/{session_id}")
async def clear_history(session_id: str):
    """清空指定會話的歷史記錄"""
    if session_id in sessions:
        del sessions[session_id]
        return {"message": f"Session {session_id} cleared"}
    else:
        raise HTTPException(status_code=404, detail="Session not found")


@router.get("/sessions")
async def list_sessions():
    """列出所有活躍的會話"""
    return {
        "sessions": [
            {
                "session_id": sid,
                "message_count": len(history)
            }
            for sid, history in sessions.items()
        ]
    }


# 使用範例
"""
# 第一輪對話（不提供 session_id，系統會創建）
POST /chat
{
    "message": "I want to order a pizza."
}

# 回應
{
    "session_id": "abc-123-def",
    "responses": [...],
    "history": [
        {"role": "user", "content": "I want to order a pizza."},
        {"role": "assistant", "content": "What pizza would you like..."}
    ]
}

# 第二輪對話（帶入 session_id 繼續對話）
POST /chat
{
    "message": "I want Margherita Pizza",
    "session_id": "abc-123-def"
}

# 查看歷史
GET /history/abc-123-def

# 清空歷史
DELETE /history/abc-123-def
"""