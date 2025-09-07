import json
import datetime
import sys
import os


FILEPATH = 'tasks.json'
status = ['done', 'todo', 'in-progress']
marked_status = ['mark-todo', 'mark-in-progress', 'mark-done']

def print_help():
	print("""
Usage:
  python task.py add <description>         # Adding a new task
  python task.py update <id> <description> # Updating tasks
  python task.py delete <id>               # Deleting tasks
  python task.py mark-todo <id>            # Marking a task as in progress or done
  python task.py mark-in-progress <id>     
  python task.py mark-done <id>            
  python task.py list                      # Listing all tasks
  python task.py list <status>             # Listing tasks by status
    """)
def get_next_id(tasks):
	if not tasks:
		return 1
	return max(int(t['id']) for t in tasks) + 1
 
# 
def load_data():
	if os.path.exists(FILEPATH) and os.path.getsize(FILEPATH) != 0:
		with open(FILEPATH, 'r', encoding='utf-8') as file:
			content = file.read().strip()
			return json.loads(content)
	else:
		with open(FILEPATH, 'w') as file:
			pass
		return []

def reset_and_write_data_from_scratch(data):
# write new info from data valuable
	with open(FILEPATH, 'w', encoding='utf-8') as file:
		json.dump(data, file, indent=3)

def add_task(description):
	tasks = load_data()
	time_now = str(datetime.date.today())
	ID = get_next_id(tasks)

	new_task = {
		'id' : str(ID),
		'description' : description,
		'status' : 'todo',
		'createdAt' : time_now,
		'updatedAt' : time_now
	}

	tasks.append(new_task)

	with open(FILEPATH, 'w', encoding='utf-8') as file:
		json.dump(tasks, file, indent=3)

	print("Task was added successfully")

def update_task(ID, *description):
	tasks = load_data()
	if tasks == []:
		return 'No tasks to update.'

	desc_or_status = description[0]

	if int(ID) >= len(tasks):
		print('Index error')
		return 

	for task in tasks:
		if task['id'] == str(ID):
			if desc_or_status in status:
				task['status'] = desc_or_status
				task['updatedAt'] = str(datetime.date.today())
				print("Task's status was updated successfully")
			else:
				task['description'] = desc_or_status
				task['updatedAt'] = str(datetime.date.today())
				print("Task's description was updated successfully")

	reset_and_write_data_from_scratch(tasks)

# В этом варианте айди остаются старые
def delete_task(ID):
	tasks = load_data()
	if int(ID) <= len(tasks):
		tasks = [t for t in tasks if t['id'] != str(ID)]
		reset_and_write_data_from_scratch(tasks)
		print("Task was deleted successfully")
	else:
		print('Index error')
	

def display_list(status=None):
	tasks = load_data()
	newList = []
	if status:
		for task in tasks:
			if task['status'] == status[0]:
				newList.append(task)
	else:
		newList = tasks

	print(f"List sorted by {str(status[0])}" if status else "List of tasks.")

	for task in newList:
		print(f"{task['id']}.{task['description']}\n\tcreatedAt - {task['createdAt']}\n\tupdatedAt - {task['updatedAt']}\n")

def main():
	if len(sys.argv) > 1:

		cmd = sys.argv[1]

		if cmd == 'add':
			if len(sys.argv) < 3:
				print_help()
			else:
				description = ' '.join(sys.argv[2:])
				add_task(description)

		elif cmd == 'update':
			ID = sys.argv[2]
			description = ' '.join(sys.argv[3:])
			update_task(ID, description)

		elif cmd == 'delete':
			delete_task(sys.argv[2])

		elif cmd == 'list':
			if len(sys.argv) > 2 and sys.argv[2] in marked_status:
				display_list(sys.argv[2])
			else:
				display_list()
	else:
		print_help()


if __name__ == "__main__":
	main()
