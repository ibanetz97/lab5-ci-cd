pipeline {
    agent { label 'python-agent' }

    stages {
        stage('Environment & Isolation Check') {
            steps {
                sh 'echo "Running on isolated node: $(hostname) | User: $(whoami) | Branch: $BRANCH_NAME"'
            }
        }

        stage('Static Code Analysis (Pylint)') {
            steps {
                sh 'pylint --rcfile=.pylintrc app.py'
            }
        }

        stage('Production Branch Stage') {
            when { branch 'main' }
            steps {
                sh 'echo "MAIN branch: Quality gate passed, ready for production release!"'
                sh 'python3 app.py'
            }
        }

        stage('Development Branch Stage') {
            when { branch 'dev' }
            steps {
                sh 'echo "DEV branch: Running development preview checks..."'
                sh 'python3 app.py'
            }
        }
    }
}
