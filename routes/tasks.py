from flask import Blueprint, request, redirect, url_for, session, flash, render_template
from models.task_model import TaskModel

# Create a tasks blueprint
tasks_bp = Blueprint('tasks', __name__)

@tasks_bp.route('/task/add', methods=['POST'])
def add_task():
    # Route guard: Ensure user is logged in
    if 'user_id' not in session:
        return redirect(url_for('auth.login'))
        
    # Get form data from the user interface
    title = request.form.get('title')
    description = request.form.get('description')
    priority = request.form.get('priority', 'Medium')
    category = request.form.get('category', 'Personal')
    due_date = request.form.get('due_date')
    status = 'Pending' # New tasks start out as Pending
    user_id = session['user_id']

    if not title:
        flash("Task title is required!", "error")
        return redirect(url_for('dashboard'))

    # Call our TaskModel Chef to insert it into SQLite
    TaskModel.create_task(title, description, priority, status, category, due_date, user_id)
    flash("Task created successfully!", "success")
    return redirect(url_for('dashboard'))


@tasks_bp.route('/task/update/<int:task_id>', methods=['POST'])
def update_task_status(task_id):
    if 'user_id' not in session:
        return redirect(url_for('auth.login'))
        
    user_id = session['user_id']
    
    # In a simple toggle action, we fetch updated details or status from form
    title = request.form.get('title')
    description = request.form.get('description')
    priority = request.form.get('priority')
    status = request.form.get('status') # e.g., 'Completed' or 'Pending'
    category = request.form.get('category')
    due_date = request.form.get('due_date')

    # Update the record safely ensuring user ownership
    TaskModel.update_task(task_id, user_id, title, description, priority, status, category, due_date)
    flash("Task updated!", "success")
    return redirect(url_for('dashboard'))


@tasks_bp.route('/task/delete/<int:task_id>', methods=['POST', 'GET'])
def delete_task(task_id):
    if 'user_id' not in session:
        return redirect(url_for('auth.login'))
        
    user_id = session['user_id']
    
    # Delete task safely using IDOR checks built into our model
    TaskModel.delete_task(task_id, user_id)
    flash("Task deleted completely.", "success")
    return redirect(url_for('dashboard'))