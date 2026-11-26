pipeline {
    agent any

    stages {
        stage('Prepare') {
            steps {
                echo "Hello Jenkins! I'm ready for you!"
                sh 'echo ready > status.txt'
            }
        }

        stage('Test') {
            steps {
                sh 'grep -x ready status.txt'
            }
        }
    }
}
