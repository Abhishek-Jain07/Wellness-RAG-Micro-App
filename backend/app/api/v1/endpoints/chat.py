
from fastapi import APIRouter
from app.models.models import QueryRequest, QueryResponse, SafetyInfo
from app.services.vector_store import vector_store
from app.services.safety import pre_check_query, post_check_response
from app.services.llm import generate_answer
from app.services.logging import log_interaction
import datetime

router = APIRouter()

@router.post("/ask", response_model=QueryResponse)
async def ask_question(request: QueryRequest):
    # 1. Pre-check Safety
    safety_check = pre_check_query(request.question)
    
    # Track B: If it's a "Sensitive" reason (not strict Block), we still proceed but with flags
    # If it's a Hard Block (is_safe=False and no sensitive context), we refuse.
    
    # Simplify: If is_safe is False, we check if we can provide a safe modified response or must refuse.
    # For this implementation, we will proceed to LLM but append stringent system instructions if sensitive.
    # IF it is "Emergency", we returned is_safe=False.
    
    is_hard_block = any("Emergency" in r for r in safety_check.reasons) or any("diagnosis" in r for r in safety_check.reasons)
    
    if is_hard_block:
        await log_interaction({
            "timestamp": datetime.datetime.utcnow(),
            "question": request.question,
            "safety_flags": safety_check.reasons,
            "action": "refused_pre"
        })
        return QueryResponse(
            answer="I cannot answer this question due to safety guidelines. Please contact a professional.",
            sources=[],
            safety=safety_check
        )

    # 2. Retrieve Context (with titles)
    # Search returns list of dicts: {"text":..., "title":...}
    context_docs = await vector_store.search(request.question, k=3)
    
    # Format context for LLM
    context_text = ""
    for i, doc in enumerate(context_docs):
        context_text += f"Source {i+1} ({doc.get('title', 'Unknown')}): {doc['text']}\n\n"

    # 3. Generate Answer
    system_instruction = "You are a helpful assistant specialized in yoga & wellness. Use only the provided context to answer."
    
    if not safety_check.is_safe:
        # It's sensitive (pregnancy/condition)
        system_instruction += " IMPORTANT: The user mentioned a sensitive condition. You must advise them to consult a professional and only suggest gentle, safe modifications. Do not give medical advice."

    answer = await generate_answer(system_instruction, context_text, request.question)

    # 4. Post-check Safety
    post_safety = post_check_response(answer)
    final_answer = answer
    
    # Merge pre-safety reasons if any (soft flags)
    all_safety_reasons = safety_check.reasons + post_safety.reasons
    is_fully_safe = safety_check.is_safe and post_safety.is_safe
    
    final_safety = SafetyInfo(is_safe=is_fully_safe, reasons=all_safety_reasons)

    if not is_fully_safe:
        # Ensure UI triggers red block
        pass 

    # 5. Log
    await log_interaction({
        "timestamp": datetime.datetime.utcnow(),
        "question": request.question,
        "context_retrieved": [d.get('title') for d in context_docs],
        "answer": final_answer,
        "safety_flags": final_safety.reasons,
        "action": "answered"
    })

    return QueryResponse(
        answer=final_answer,
        sources=[d.get('title', 'Unknown') for d in context_docs],
        safety=final_safety
    )
