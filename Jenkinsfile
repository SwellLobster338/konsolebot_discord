properties([disableConcurrentBuilds()])

pipeline {
    agent any

    environment {
        SHORTHASH = "${sh(script:'git rev-parse --short HEAD', returnStdout: true).trim()}"
    }

    stages {
        stage('Build') {
            steps {
                echo "========== Building image =========="
                sh 'docker build -t konsolebot/bot:$SHORTHASH .'
                echo "Build success"
            }
        }

        stage('Run') {
            steps {
                echo "========== Running container =========="

                sh 'docker rm -f konsolebot_container &> /dev/null'

                waitUntil {
                    script {
                        sh 'docker wait konsolebot_container &> /dev/null'
                        return true
                    }
                }

                sh 'docker run -d --name konsolebot_container -v /opt/konsolebot/bot/db/:/usr/src/app/db konsolebot/bot:$SHORTHASH'

                echo "Container created!"
            }
        }
    }
}
