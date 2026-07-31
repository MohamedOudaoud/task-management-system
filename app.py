from flask import Flask, render_template, session, redirect, url_for, request
from routes.auth import auth_bp
from routes.tasks import tasks_bp
from models.task_model import TaskModel

app = Flask(__name__)
app.secret_key = 'taskflow_secret_key_for_development'

# Register Blueprints
app.register_blueprint(auth_bp)
app.register_blueprint(tasks_bp)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/dashboard')
def dashboard():
    if 'user_id' not in session:
        return redirect(url_for('auth.login'))
    
    user_id = session['user_id']
    
    # Extract URL query parameters from search inputs or dropdown filters
    search_term = request.args.get('search', '').strip()
    status_filter = request.args.get('status', '').strip()
    priority_filter = request.args.get('priority', '').strip()
    
    # Process query search filtering via the data layer
    if search_term or status_filter or priority_filter:
        user_tasks = TaskModel.filter_and_search_tasks(
            user_id, 
            search_term=search_term if search_term else None,
            status_filter=status_filter if status_filter else None,
            priority_filter=priority_filter if priority_filter else None
        )
    else:
        # Default fallback: fetch everything
        user_tasks = TaskModel.get_user_tasks(user_id)
        
    # Fetch real-time analytics summary counters
    stats = TaskModel.get_task_counts(user_id)
    
    # Pass data down into our HTML dashboard
    return render_template(
        'dashboard.html', 
        tasks=user_tasks, 
        stats=stats, 
        username=session['username'],
        current_search=search_term,
        current_status=status_filter,
        current_priority=priority_filter
    )

if __name__ == '__main__':
    app.run(debug=True)