
pipeline {
    agent any

    environment {
        BASE_URL = 'https://www.saucedemo.com/'
        APP_USERNAME = 'standard_user'
        APP_PASSWORD = 'secret_sauce'
    }

    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Install Dependencies') {
            steps {
                sh '''
                    python3 -m venv .venv
                    .venv/bin/pip install -r requirements.txt
                    .venv/bin/python -m playwright install chromium
                '''
            }
        }

        stage('Run Playwright Tests') {
            steps {
                sh '''
                    .venv/bin/python -m pytest -v
                '''
            }
        }

        stage('Generate Allure Report') {
            steps {
                sh '''
                    npx --yes allure-commandline generate allure-results --clean -o allure-report
                '''
            }
        }
    }

    post {
        always {
            archiveArtifacts artifacts: 'allure-report/**,allure-results/**,screenshots/**', allowEmptyArchive: true
        }
    }
}
