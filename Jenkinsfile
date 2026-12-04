pipeline {
    agent any
    options { timestamps() }
    stages {
        stage('Build') {
            steps { bat 'docker build -t xss-app:latest .' }
        }
        stage('Test') {
            steps { bat 'docker run --rm xss-app:latest python -c "import app; print(\'import OK\')"' }
        }
        stage('SAST - Bandit') {
            steps {
                bat 'docker run --rm -v "%WORKSPACE%":/src -w /src python:3.12-slim sh -c "pip install -q bandit && bandit -r app.py -f txt -o bandit-report.txt; cat bandit-report.txt" || exit /b 0'
            }
        }
        stage('Dependencias - pip-audit') {
            steps {
                bat 'docker run --rm -v "%WORKSPACE%":/src -w /src python:3.12-slim sh -c "pip install -q pip-audit && pip-audit -r requirements.txt | tee pip-audit-report.txt" || exit /b 0'
            }
        }
        stage('Deploy') {
            steps {
                bat 'docker network create zapnet 2>nul || exit /b 0'
                bat 'docker rm -f xss-app 2>nul || exit /b 0'
                bat 'docker run -d --name xss-app --network zapnet -p 5000:5000 xss-app:latest'
                bat 'ping -n 6 127.0.0.1 >nul'
            }
        }
        stage('OWASP ZAP') {
            steps {
                bat 'if exist zap-report.html del /f /q zap-report.html'
                bat 'docker run --rm --network zapnet -v "%WORKSPACE%":/zap/wrk:rw ghcr.io/zaproxy/zaproxy:stable zap-full-scan.py -t "http://xss-app:5000/?input=test" -m 2 -T 8 -r zap-report.html || exit /b 0'
                bat 'if exist zap-report.html (echo Reporte ZAP generado) else (echo ERROR: ZAP no genero reporte & exit /b 1)'
            }
        }
    }
    post {
        always { archiveArtifacts artifacts: '*-report.*', allowEmptyArchive: true }
    }
}
