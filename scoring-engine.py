competency_keywords = {
    "empathy": ["calm", "understand", "support", "comfort", "patient", "gentle"],
    "safety": ["safe", "space", "quiet", "reduce", "remove", "environment"],
    "observation": ["observe", "trigger", "behavior", "data", "antecedent", "notice"],
    "reinforcement": ["reinforce", "reward", "praise", "positive", "preferred", "motivate"],
    "communication": ["clear", "simple", "step", "explain", "visual", "instruction"],
    "next_step": ["next", "then", "routine", "plan", "transition"],
    "documentation": ["document", "record", "note", "supervision", "progress"]
}

def score_response(response):
    response = response.lower()
    result = {}

    for competency, keywords in competency_keywords.items():
        matched = [word for word in keywords if word in response]
        result[competency] = {
            "score": 1 if matched else 0,
            "matched_keywords": matched
        }

    total_score = sum(item["score"] for item in result.values())
    readiness_score = round((total_score / len(competency_keywords)) * 100, 2)

    return {
        "competency_scores": result,
        "total_score": total_score,
        "readiness_score": readiness_score
    }

if __name__ == "__main__":
    sample_response = """
    I would stay calm, make sure the child is safe, observe the trigger,
    use simple communication, reinforce positive behavior, and document
    the response for supervision.
    """

    print(score_response(sample_response))
