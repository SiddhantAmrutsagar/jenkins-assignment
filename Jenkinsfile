
pipeline {

    agent any

    options {
        skipDefaultCheckout(true)
    }

    triggers {
        pollSCM('H/2 * * * *')
    }

    stages {

        stage('Checkout') {
            steps {
                echo 'Downloading source code from GitHub'
                checkout scm
            }
        }

        stage('Build') {
            steps {
                echo 'Building Python Application - Version 2'
                bat 'python --version'
                bat 'python -m py_compile app.py'
                bat 'python app.py'
            }
        }

        stage('Test') {
            steps {
                echo 'Running Application Tests'
                bat 'python test_app.py'
            }
        }

        stage('Deploy') {
            steps {
                echo 'Deploying Application'

                bat '''
                    if not exist deployment mkdir deployment
                    copy /Y app.py deployment\\app.py
                '''

                archiveArtifacts artifacts: 'deployment/app.py'

                echo 'Deployment Completed Successfully'
            }
        }
    }

    post {
        success {
            echo 'Pipeline Completed Successfully'
        }

        failure {
            echo 'Pipeline Execution Failed'
        }
    }
}
