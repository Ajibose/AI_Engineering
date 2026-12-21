def collect_citations(chunk_ids, found=None):
    if found is None:
        found = []
        
    for chunk_id in chunk_ids:
        if chunk_id not in found:
            found.append(chunk_id)
    return found


first = collect_citations(["04_business_travel_policy#4"])     # user A's question
second = collect_citations(["01_annual_leave_policy#3"])       # user B's question
print(first)
print(second)