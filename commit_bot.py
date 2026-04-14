#!/usr/bin/env python3
import os
import random
import time
import subprocess
from datetime import datetime

class CommitBot:
    def __init__(self, repo_path, delay=5):
        self.repo_path = repo_path
        self.delay = delay
        self.commit_messages = [
            "fix: minor bug fix",
            "feat: add new feature",
            "docs: update documentation",
            "refactor: code cleanup",
            "style: formatting changes",
            "test: add unit tests",
            "chore: update dependencies",
            "perf: performance improvements",
            "build: build system changes",
            "ci: CI/CD updates"
        ]
        
        self.file_templates = {
            "readme.md": [
                "# Project README\n\nThis is an automated project.",
                "# Project README\n\n## Features\n- Feature 1\n- Feature 2",
                "# Project README\n\n## Installation\n\n```bash\nnpm install```",
                "# Project README\n\n## Usage\n\nRun the bot with python bot.py"
            ],
            "config.json": [
                '{\n  "version": "1.0.0",\n  "name": "project"\n}',
                '{\n  "version": "1.1.0",\n  "name": "project",\n  "debug": false\n}',
                '{\n  "version": "1.2.0",\n  "name": "project",\n  "debug": true,\n  "timeout": 30\n}'
            ],
            "utils.py": [
                "def hello():\n    return 'Hello World'",
                "def hello():\n    return 'Hello World'\n\ndef goodbye():\n    return 'Goodbye'",
                "import random\n\ndef hello():\n    return 'Hello World'\n\ndef goodbye():\n    return 'Goodbye'\n\ndef random_number():\n    return random.randint(1, 100)"
            ]
        }
    
    def run_command(self, command):
        result = subprocess.run(command, shell=True, cwd=self.repo_path, 
                              capture_output=True, text=True)
        return result.returncode, result.stdout, result.stderr
    
    def make_random_change(self):
        """Create a random change in a file"""
        if not os.path.exists(self.repo_path):
            os.makedirs(self.repo_path)
        
        # Choose a random file
        filename = random.choice(list(self.file_templates.keys()))
        filepath = os.path.join(self.repo_path, filename)
        
        # Choose a random content template
        templates = self.file_templates[filename]
        content = random.choice(templates)
        
        # Add a random comment or change
        if os.path.exists(filepath):
            with open(filepath, 'r', encoding='utf-8') as f:
                existing_content = f.read()
            # With a 50% chance, add a new line
            if random.random() > 0.5:
                content = existing_content + f"\n# Auto-generated at {datetime.now()}"
        else:
            content = content + f"\n# Created at {datetime.now()}"
        
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)
        
        return filename
    
    def commit(self, filename):
        """Make a commit with a random message"""
        # Add the file
        self.run_command(f'git add "{filename}"')
        
        # Choose a random commit message
        message = random.choice(self.commit_messages)
        message += f" - {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}"
        
        # Make commit
        returncode, stdout, stderr = self.run_command(f'git commit -m "{message}"')
        
        if returncode == 0:
            print(f"[OK] Commit successful: {message}")
            return True
        else:
            print(f"[ERROR] Commit error: {stderr}")
            return False
    
    def run(self, num_commits=10):
        """Run bot to create specified number of commits"""
        print(f"Starting bot to create {num_commits} commits...")
        print(f"Delay between commits: {self.delay} seconds")
        print("-" * 50)
        
        successful_commits = 0
        
        for i in range(num_commits):
            print(f"\n[{i+1}/{num_commits}] Creating commit...")
            
            # Make random change
            filename = self.make_random_change()
            print(f"  Modified file: {filename}")
            
            # Commit
            if self.commit(filename):
                successful_commits += 1
            
            # Wait before next commit
            if i < num_commits - 1:
                print(f"  Waiting {self.delay} seconds...")
                time.sleep(self.delay)
        
        print("\n" + "-" * 50)
        print(f"Done! Successfully created {successful_commits}/{num_commits} commits")

if __name__ == "__main__":
    # Repository path
    repo_path = r"c:\Users\ClassTime\Documents\GitHub\testBot"
    
    # Create and run bot
    bot = CommitBot(repo_path, delay=3)
    bot.run(num_commits=20)
