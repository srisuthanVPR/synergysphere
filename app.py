from flask import Flask, jsonify, request
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

# Mock data for demonstration
projects = [
    {
        'id': 1,
        'title': 'Website Redesign',
        'status': 'active',
        'progress': 75,
        'due_date': '2023-08-30',
        'description': 'Redesigning company website with modern UI/UX',
        'team': ['JD', 'MK', 'SR']
    },
    # More projects...
]

@app.route('/api/projects', methods=['GET'])
def get_projects():
    return jsonify(projects)

@app.route('/api/projects', methods=['POST'])
def create_project():
    new_project = request.get_json()
    projects.append(new_project)
    return jsonify({'message': 'Project created successfully'}), 201

if __name__ == '__main__':
    app.run(debug=True)