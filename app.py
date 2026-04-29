from flask import Flask, request, redirect

app = Flask(__name__)

tasks = []

@app.route('/')
def home():
    task_list = ""
    for i, task in enumerate(tasks):
        task_list += f"{i}. {task} <a href='/delete/{i}'>Delete</a><br>"
    
    return f"""
    <h1>Todo App</h1>
    <form method='POST' action='/add'>
        <input type='text' name='task' placeholder='Enter task'>
        <button type='submit'>Add</button>
    </form>
    <br>
    {task_list}
    """

@app.route('/add', methods=['POST'])
def add():
    task = request.form.get('task')
    tasks.append(task)
    return redirect('/')

@app.route('/delete/<int:index>')
def delete(index):
    if index < len(tasks):
        tasks.pop(index)
    return redirect('/')

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)