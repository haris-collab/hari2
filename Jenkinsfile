pipeline {
    agent any
    environment {
        // Define variables for easy configuration
        IMAGE_NAME = 'bluewave-svc'
        IMAGE_TAG = '3'
        CONTAINER_NAME = 'bluewave-flask-svc'
        HOST_PORT = '12048'
        CONTAINER_PORT = '5000'
    }
    stages {
        stage('Pre-check Docker') {
            steps {
                script {
                    // Check if the Docker daemon is running. This makes the pipeline fail clearly.
                    def dockerStatus = sh(script: 'docker info', returnStatus: true)
                    if (dockerStatus != 0) {
                        error('Docker daemon is not running or Docker command is unavailable. Pipeline requires Docker.')
                    } else {
                        echo 'Docker environment verified successfully.'
                    }
                }
            }
        }
        stage('Build Image') {
            steps {
                // Build the image and tag it as required (bluewave-svc:3)
                sh "docker build -t ${IMAGE_NAME}:${IMAGE_TAG} ."
            }
        }
        stage('Run Container') {
            steps {
                script {
                    // 1. Remove any pre-existing container with the same name
                    sh "docker rm -f ${CONTAINER_NAME} || true"

                    // 2. Run the new container, mapping the required ports
                    sh "docker run -d --name ${CONTAINER_NAME} -p ${HOST_PORT}:${CONTAINER_PORT} ${IMAGE_NAME}:${IMAGE_TAG}"
                    echo "Container ${CONTAINER_NAME} started and listening on host port ${HOST_PORT}."
                }
            }
        }
    }
}
