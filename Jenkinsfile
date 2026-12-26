pipeline {
    agent any
    // Pull su github
    triggers {
        pollSCM('* * * * *')
    }
    environment {
        IMAGE_NAME     = 'sentiment-analyzer-api'
        CONTAINER_NAME = 'sentiment-analyzer-api'
        DOCKER_NETWORK = 'devops_default'
    }

    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Build Docker Image') {
            steps {
                sh """
                    docker build \
                        -t ${IMAGE_NAME}:${BUILD_NUMBER} \
                        -t ${IMAGE_NAME}:latest .
                """
            }
        }

        stage('Test') {
            steps {
                // Eseguo i test
                sh "docker run --rm ${IMAGE_NAME}:${BUILD_NUMBER} pytest -v"
            }
        }

        stage('Deploy & Smoke Test') {
            steps {
                sh """
                    docker network inspect ${DOCKER_NETWORK} >/dev/null 2>&1 || docker network create ${DOCKER_NETWORK}
                    docker rm -f ${CONTAINER_NAME} || true
                    docker run -d \
                        --name ${CONTAINER_NAME} \
                        --network ${DOCKER_NETWORK} \
                        --network-alias api \
                        -p 8000:8000 \
                        --restart unless-stopped \
                        ${IMAGE_NAME}:${BUILD_NUMBER}

                    sleep 3
                    docker exec ${CONTAINER_NAME} python -c "import urllib.request; r = urllib.request.urlopen('http://127.0.0.1:8000/health'); assert r.status == 200; print(r.read().decode())"
                """
            }
        }
    }

    post {
        success {
            echo "Pipeline '${env.JOB_NAME}' #${env.BUILD_NUMBER} completata con SUCCESSO! Servizio distribuito e operativo."
        }
        failure {
            echo "Pipeline '${env.JOB_NAME}' #${env.BUILD_NUMBER} FALLITA! Controllare i log: ${env.BUILD_URL}"
        }
    }
}