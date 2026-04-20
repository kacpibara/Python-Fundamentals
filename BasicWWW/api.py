from flask import Flask, jsonify

app = Flask(__name__)

@app.route('/')
def home():
    return 'Hello, World!'

@app.route('/profile-text')
def show_profile_text():
    profile_data = {
        'name': 'Kacper',
        'city': 'Warsaw',
        'favorite_os': 'Windows'
    }
    profile_info = '\n'.join([f'{key}: {value}' for key, value in profile_data.items()])
    return f'Welcome to my profile: {profile_info}'

@app.route('/techstacks-text')
def show_tech_stacks_text():
    tech_stacks = ['C#', 'JavaScript', 'Java', 'Python']
    return 'Tech stacks: ' + ', '.join(tech_stacks)

@app.route('/profile-json')
def show_profile():
    profile_data = {
        'name': 'Kacper',
        'city': 'Warsaw',
        'favorite_os': 'Windows'
    }
    return jsonify(profile_data)

@app.route('/techstacks-json')
def show_tech_stacks_json():
    tech_stacks = ['C#', 'JavaScript', 'Java', 'Python']
    return jsonify(tech_stacks)

if __name__ == '__main__':
    app.run(debug=True)