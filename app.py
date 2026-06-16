from flask import Flask, render_template, request, redirect

app = Flask(__name__)

tasks = []

@app.route('/')
def home():
    return render_template('index.html', tasks=tasks)

@app.route('/add', methods=['POST'])
def add_task():
    task = request.form['task']

    if task.strip():
        tasks.append(task)

    return redirect('/')

@app.route('/delete/<int:index>')
def delete_task(index):
    if 0 <= index < len(tasks):
        tasks.pop(index)

    return redirect('/')

@app.route('/edit/<int:index>')
def edit_task(index):
    return render_template(
        'edit.html',
        task=tasks[index],
        index=index
    )

@app.route('/update/<int:index>', methods=['POST'])
def update_task(index):
    tasks[index] = request.form['task']
    return redirect('/')

if __name__ == '__main__':
    app.run(debug=True, port=9000)