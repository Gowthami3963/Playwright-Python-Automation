pipeline {
    agent any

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
                    mkdir -p reports
                    .venv/bin/python -m pytest -v --html=reports/report.html --self-contained-html
                '''
            }
        }
    }

    post {
        always {
            archiveArtifacts artifacts: 'reports/**,screenshots/**,allure-results/**', allowEmptyArchive: true
        }
    }
}
