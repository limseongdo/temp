import json
a = {"math", "programming"}
b = {"programming", "english"}
print(sorted(a & b)) 
student = {"name":"민수", "subjects": sorted(a | b)}  
print(json.dumps(student, ensure_ascii=False))