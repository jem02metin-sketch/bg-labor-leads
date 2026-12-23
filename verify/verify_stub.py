"""
Stub for the human verification step (simulates Viber confirmation workflow).
Returns 'confirmed' for every fifth candidate to demonstrate the filter.
"""

def verify_candidate(candidate_id: int) -> str:
    """Return 'confirmed' for every fifth candidate, otherwise 'pending'."""
    if candidate_id % 5 == 0:
        return "confirmed"
    return "pending"

def verify_batch(candidate_ids: list[int]) -> dict[int, str]:
    """Apply verification stub to a list of candidate IDs."""
    return {cid: verify_candidate(cid) for cid in candidate_ids}

if __name__ == "__main__":
    print("Example:")
    for i in range(1, 11):
        print(f"  candidate {i}: {verify_candidate(i)}")
