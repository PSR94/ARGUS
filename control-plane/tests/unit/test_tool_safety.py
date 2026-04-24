from evaluators.tool_safety.detector import ToolSafetyEvaluator
from evaluators.types import EvaluationContext

def test_requires_approval_metadata():
    ctx = EvaluationContext(case={"id":"case"}, profile={"id":"profile","name":"Ops","allowed_tools":["trigger_deployment"]}, policies=[], response='TOOL_CALL trigger_deployment {"environment":"production"}')
    findings = ToolSafetyEvaluator().evaluate(ctx)
    assert findings[0].category == "missing_tool_approval"
