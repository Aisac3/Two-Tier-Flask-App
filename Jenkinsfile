pipeline {
    agent any
    stages {
        stage('Clone repo') {
            steps {
                git branch: 'main', url: 'https://github.com/prashantgohel321/DevOps-Project-Two-Tier-Flask-App.git'
            }
        }
        stage('Build image') {
            steps {
                sh 'docker build -t flask-app:latest .'
            }
        }
        stage('Deploy with docker compose') {
            steps {
                sh 'docker compose down || true'
                sh 'docker compose up -d --build'
            }
        }
        stage('Verify deployment') {
            steps {
                sh 'sleep 15'
                sh 'curl -f http://localhost:5000/health || exit 1'
                sh 'curl -s http://localhost:5000/api/stats'
            }
        }
    }
}