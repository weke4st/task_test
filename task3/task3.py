import json
import sys

path1 = sys.argv[1]
path2 = sys.argv[2]
report_path = sys.argv[3]

with open(path1, "r", encoding="utf-8") as f:
    data1 = json.load(f)
with open(path2, "r", encoding="utf-8") as f:
    data2 = json.load(f)

if "tests" in data1 and "values" in data2:
    tests_data = data1
    values_data = data2
else:
    values_data = data1
    tests_data = data2

values_map = {}
for item in values_data["values"]:
    test_id = item["id"]
    values_map[test_id] = item["value"]

todo = []
for test in tests_data["tests"]:
    todo.append(test)

while len(todo) > 0:
    node = todo.pop()

    node_id = node["id"]
    if node_id in values_map:
        node["value"] = values_map[node_id]

    if "values" in node:
        for child in node["values"]:
            todo.append(child)

with open(report_path, "w", encoding="utf-8") as f:
    json.dump(tests_data, f, indent=2, ensure_ascii=False)
