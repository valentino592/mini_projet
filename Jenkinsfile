pipeline {
    agent any
    stages {
        stage('Checkout') {
            steps { git '.' }
        }
        stage('Build Backend Docker') {
            steps { sh 'docker build -t quotes-backend ./backend' }
        }
        stage('Build Frontend Docker') {
            steps { sh 'docker build -t quotes-frontend ./frontend' }
        }
        stage('Run Containers') {
            steps {
                sh 'docker rm -f quotes-backend || true'
                sh 'docker rm -f quotes-frontend || true'
                sh 'docker run -d -p 5000:5000 --name quotes-backend quotes-backend'
                sh 'docker run -d -p 8080:80 --name quotes-frontend quotes-frontend'
            }
        }
        stage('Test API') {
            steps { sh 'curl http://localhost:5000/quote' }
        }
    }
}
