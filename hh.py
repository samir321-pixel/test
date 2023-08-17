data = [
    {
        "User id": 0,
        "User": "Shrey",
        "id": "19",
        "Activities": ["bunjee"],
    },
    {
        "User id": 1,
        "User": "Shrey",
        "id": "21",
        "Activities": ["flyfox"]
    },
    {
        "User id": 2,
        "User": "Kshitij",
        "id": "21",
        "Activities": ["flyfox"]
    },
]

merged_data = {}
for item in data:
    user_id = item["User id"]
    user = item["User"]
    activity = item["Activities"]
    user_key = f"{user}"
    if user_key in merged_data:
        merged_data[user_key]["Activities"].extend(activity)
    else:
        # print(activity)
        merged_data[user_key] = {
            "User id": user_id,
            "User": user,
            "id": item["id"],
            "Activities": activity,
        }

results = list(merged_data.values())
print(results)
output = [
    {
        "User id": 0,
        "User": "Shrey",
        "id": "19_21",
        "Activities": ["bunjee", "flyfox"],
    },
    {
        "User id": 2,
        "User": "Kshitij",
        "id": "21",
        "Activities": ["flyfox"]
    }
]
