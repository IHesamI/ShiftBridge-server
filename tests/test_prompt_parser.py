import pytest
from ai_service import LocalLLMShiftAssistant

def make_assistant():
    # Create assistant without calling __init__ (no OpenAI / DB needed)
    return LocalLLMShiftAssistant.__new__(LocalLLMShiftAssistant)

def test_extract_shift_id():
    assistant = make_assistant()
    result = assistant.extract_entities_fallback("Find cover for shift 12")
    assert result.get("shift_id") == 12

def test_extract_shift_id_with_hash():
    assistant = make_assistant()
    result = assistant.extract_entities_fallback("Reschedule shift #45 please")
    assert result.get("shift_id") == 45

def test_extract_proj_id():
    assistant = make_assistant()
    result = assistant.extract_entities_fallback("Check project 7 status")
    assert result.get("proj_id") == 7

def test_extract_both_ids():
    assistant = make_assistant()
    result = assistant.extract_entities_fallback("Move shift 12 to project 99")
    assert result.get("shift_id") == 12
    assert result.get("proj_id") == 99

def test_no_entities_returns_empty_or_dict():
    assistant = make_assistant()
    result = assistant.extract_entities_fallback("Hello, how are you?")
    assert isinstance(result, dict)
    assert result.get("shift_id") is None
    assert result.get("proj_id") is None
