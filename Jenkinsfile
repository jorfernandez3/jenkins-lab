pipeline {
    agent any

    stages {
        stage('Installing Dependencies') {
            steps {
                sh 'python3 -m venv --clear .venv'
                sh '.venv/bin/python -m pip install -r requirements.txt'
                echo "Hello Jenkins! I'm ready for you!"
            }
        }

        stage('Test') {
            steps {
                sh '.venv/bin/python -m pytest -q'
            }
        }
    }
}
