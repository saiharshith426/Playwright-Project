
pipeline {
    agent any

    stages {

        stage('Checkout') {
            steps {
                echo 'Getting code from GitHub'
                checkout scm
            }
        }

        stage('Setup Python') {
            steps {
                echo 'Setting up Python environment'

                sh '''
                    python3 --version
                    python3 -m venv jenkins-env
                    jenkins-env/bin/pip install --upgrade pip
                '''
            }
        }

        stage('Install Dependencies') {
            steps {
                sh '''
                    jenkins-env/bin/pip install -r requirements.txt
                    jenkins-env/bin/python -m playwright install chromium
                '''
            }
        }

        stage('Run Tests') {
            steps {
                sh '''
                    mkdir -p reports
                    jenkins-env/bin/python -m pytest \
                    --html=reports/report.html \
                    --self-contained-html
                '''
            }
        }
    }

    post {
        always {
            archiveArtifacts artifacts: 'reports/**, screenshots/**, test-results/**',
                             allowEmptyArchive: true

            publishHTML(target: [
                reportName: 'Playwright HTML Report',
                reportDir: 'reports',
                reportFiles: 'report.html',
                keepAll: true,
                alwaysLinkToLastBuild: true,
                allowMissing: true
            ])
        }
    }
}
