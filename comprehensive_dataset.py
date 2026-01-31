"""
Comprehensive Multi-Domain Question Dataset Generator
Supports: Python, Web Development, Data Science, Cloud & DevOps, Database Design
"""

import json
import sqlite3
import random
from datetime import datetime

class ComprehensiveDatasetGenerator:
    def __init__(self):
        self.questions_data = self.get_all_questions()
    
    def get_all_questions(self):
        """Generate comprehensive questions for all domains"""
        return {
            'Python Programming': self._get_python_questions(),
            'Web Development': self._get_web_questions(),
            'Data Science': self._get_datascience_questions(),
            'Cloud & DevOps': self._get_cloud_questions(),
            'Database Design': self._get_database_questions()
        }
    
    def _get_python_questions(self):
        return [
            # S1: Logic & Flow Control
            {'skill': 'S1', 'text': 'What is the output of: print(2 + 3 * 2)?', 
             'options': ['10', '8', '7', 'Error'], 'answer': '8', 
             'explanation': 'Operator precedence: multiplication before addition'},
            {'skill': 'S1', 'text': 'Which operator has highest precedence?',
             'options': ['+', '*', '()', '='], 'answer': '()',
             'explanation': 'Parentheses have the highest precedence'},
            {'skill': 'S1', 'text': 'What does print(bool(0)) output?',
             'options': ['True', 'False', '0', 'Error'], 'answer': 'False',
             'explanation': '0 is falsy in Python'},
            
            # S2: Variables & Data Types
            {'skill': 'S2', 'text': 'Which is a mutable data type?',
             'options': ['int', 'string', 'list', 'tuple'], 'answer': 'list',
             'explanation': 'Lists can be modified after creation'},
            {'skill': 'S2', 'text': 'What is type(3.14)?',
             'options': ['int', 'float', 'str', 'bool'], 'answer': 'float',
             'explanation': 'Decimal numbers are float type'},
            {'skill': 'S2', 'text': 'How do you create a tuple with one element?',
             'options': ['(1)', '(1,)', '[1]', '{1}'], 'answer': '(1,)',
             'explanation': 'Need comma for single-element tuple'},
            
            # S3: Conditionals
            {'skill': 'S3', 'text': 'What prints: if 5 > 3: print("Yes") else: print("No")',
             'options': ['Yes', 'No', 'Error', 'None'], 'answer': 'Yes',
             'explanation': '5 is greater than 3'},
            {'skill': 'S3', 'text': 'What is x after: x = 5 if True else 10',
             'options': ['5', '10', 'True', 'Error'], 'answer': '5',
             'explanation': 'Ternary operator returns 5 when condition is True'},
            
            # S4: Loops
            {'skill': 'S4', 'text': 'How many times does loop run: for i in range(3): print(i)',
             'options': ['2', '3', '4', 'Error'], 'answer': '3',
             'explanation': 'range(3) generates 0, 1, 2'},
            {'skill': 'S4', 'text': 'What prints: for i in [1,2,3]: print(i*2)',
             'options': ['2 4 6', '1 2 3', '[2,4,6]', '123'], 'answer': '2 4 6',
             'explanation': 'Iterates through list, multiplying each by 2'},
            
            # S5: Functions
            {'skill': 'S5', 'text': 'What returns: def f(x, y=2): return x*y\nf(3)',
             'options': ['2', '3', '6', 'Error'], 'answer': '6',
             'explanation': 'Default parameter y=2, so 3*2=6'},
            {'skill': 'S5', 'text': 'What prints: def greet(name): return f"Hi {name}"\nprint(greet("Alice"))',
             'options': ['greet', 'name', 'Hi Alice', 'Error'], 'answer': 'Hi Alice',
             'explanation': 'Returns f-string with name variable'},
            
            # S6: Error Handling
            {'skill': 'S6', 'text': 'What handles division by zero?',
             'options': ['if-else', 'try-except', 'while', 'for'], 'answer': 'try-except',
             'explanation': 'Exceptions are caught with try-except blocks'},
            {'skill': 'S6', 'text': 'What is finally block used for?',
             'options': ['Error catching', 'Cleanup code', 'Loops', 'Functions'], 'answer': 'Cleanup code',
             'explanation': 'Finally always runs regardless of exceptions'},
            
            # S7: Data Structures
            {'skill': 'S7', 'text': 'What is O(1) access time for?',
             'options': ['List', 'Dictionary', 'Set', 'All'], 'answer': 'All',
             'explanation': 'Dict and Set have O(1) average case'},
            {'skill': 'S7', 'text': 'What method adds to list?',
             'options': ['add', 'append', 'insert', 'extend'], 'answer': 'append',
             'explanation': 'append() adds single element to list'},
            
            # S8: Algorithms
            {'skill': 'S8', 'text': 'What is time complexity of binary search?',
             'options': ['O(n)', 'O(log n)', 'O(n²)', 'O(1)'], 'answer': 'O(log n)',
             'explanation': 'Binary search divides search space in half'},
            {'skill': 'S8', 'text': 'Best sorting algorithm for nearly sorted data?',
             'options': ['Bubble', 'Quick', 'Insertion', 'Merge'], 'answer': 'Insertion',
             'explanation': 'Insertion sort performs well on partially sorted data'},
            
            # S9: OOP
            {'skill': 'S9', 'text': 'What is inheritance?',
             'options': ['Copying code', 'Child class using parent features', 'Creating objects', 'Methods'], 'answer': 'Child class using parent features',
             'explanation': 'Inheritance allows code reuse through class hierarchy'},
            {'skill': 'S9', 'text': 'What is encapsulation?',
             'options': ['Hiding data', 'Creating classes', 'Using loops', 'None'], 'answer': 'Hiding data',
             'explanation': 'Encapsulation protects internal state with access control'},
            
            # S10: File Handling
            {'skill': 'S10', 'text': 'How to read file safely?',
             'options': ['open()', 'with open() as f', 'read_file()', 'file()'], 'answer': 'with open() as f',
             'explanation': 'Context manager ensures file is closed properly'},
            {'skill': 'S10', 'text': 'What "w" mode does?',
             'options': ['Read', 'Write (overwrite)', 'Append', 'Execute'], 'answer': 'Write (overwrite)',
             'explanation': '"w" opens file for writing, truncating existing content'}
        ]
    
    def _get_web_questions(self):
        return [
            # S1: HTML
            {'skill': 'S1', 'text': 'What tag defines page title in browser?',
             'options': ['<h1>', '<title>', '<header>', '<meta>'], 'answer': '<title>',
             'explanation': '<title> appears in browser tab'},
            {'skill': 'S1', 'text': 'What is semantic HTML?',
             'options': ['Pretty HTML', 'Meaningful tags', 'CSS styling', 'JavaScript'], 'answer': 'Meaningful tags',
             'explanation': 'Semantic HTML uses tags that describe their meaning'},
            
            # S2: CSS
            {'skill': 'S2', 'text': 'CSS specificity order (highest to lowest)?',
             'options': ['Class, ID, Tag', 'ID, Class, Tag', 'Tag, Class, ID', 'All equal'], 'answer': 'ID, Class, Tag',
             'explanation': 'ID has highest specificity, then class, then tag'},
            {'skill': 'S2', 'text': 'What does box-model include?',
             'options': ['Content only', 'Content+Padding+Border+Margin', 'Color', 'Font'], 'answer': 'Content+Padding+Border+Margin',
             'explanation': 'Box model has 4 layers from inside out'},
            
            # S3: JavaScript Basics
            {'skill': 'S3', 'text': 'What keyword declares block-scoped variable?',
             'options': ['var', 'let', 'const', 'function'], 'answer': 'let',
             'explanation': 'let provides block scope unlike var'},
            {'skill': 'S3', 'text': 'What is typeof null in JavaScript?',
             'options': ['null', 'object', 'undefined', 'error'], 'answer': 'object',
             'explanation': 'typeof null returns "object" (known bug in JS)'},
            
            # S4: DOM Manipulation
            {'skill': 'S4', 'text': 'How to select element by ID?',
             'options': ['getElementById', 'querySelector', 'getElement', 'select'], 'answer': 'getElementById',
             'explanation': 'getElementById selects element by ID attribute'},
            {'skill': 'S4', 'text': 'Method to add event listener?',
             'options': ['on', 'bind', 'addEventListener', 'attach'], 'answer': 'addEventListener',
             'explanation': 'addEventListener registers event handler'},
            
            # S5: Forms & Validation
            {'skill': 'S5', 'text': 'HTML5 input type for email?',
             'options': ['text', 'email', 'mail', 'address'], 'answer': 'email',
             'explanation': 'type="email" provides built-in validation'},
            {'skill': 'S5', 'text': 'How to validate form submission?',
             'options': ['CSS', 'HTML5', 'JavaScript', 'All above'], 'answer': 'All above',
             'explanation': 'Validation can use HTML5 attributes, CSS, and JS'},
            
            # S6: Responsive Design
            {'skill': 'S6', 'text': 'What is mobile-first approach?',
             'options': ['Desktop first', 'Design mobile then scale up', 'Ignore mobile', 'None'], 'answer': 'Design mobile then scale up',
             'explanation': 'Mobile-first starts design from smallest screen'},
            {'skill': 'S6', 'text': 'CSS property for responsive images?',
             'options': ['width: 100%', 'max-width: 100%', 'height: auto', 'B & C'], 'answer': 'B & C',
             'explanation': 'max-width and height:auto make images responsive'},
            
            # S7: APIs & Fetch
            {'skill': 'S7', 'text': 'Which API fetches data?',
             'options': ['XMLHttpRequest', 'Fetch API', 'AJAX', 'All'], 'answer': 'All',
             'explanation': 'All three methods can fetch data from server'},
            {'skill': 'S7', 'text': 'Fetch returns what?',
             'options': ['String', 'Object', 'Promise', 'Array'], 'answer': 'Promise',
             'explanation': 'Fetch API returns a Promise'},
            
            # S8: React/Vue
            {'skill': 'S8', 'text': 'What is React Hook?',
             'options': ['Function', 'Class method', 'State management function', 'Error'], 'answer': 'State management function',
             'explanation': 'Hooks let function components use state'},
            {'skill': 'S8', 'text': 'Vue equivalent of React props?',
             'options': ['data', 'props', 'methods', 'computed'], 'answer': 'props',
             'explanation': 'props pass data from parent to child'},
            
            # S9: Backend Integration
            {'skill': 'S9', 'text': 'HTTP method for getting data?',
             'options': ['POST', 'GET', 'PUT', 'DELETE'], 'answer': 'GET',
             'explanation': 'GET retrieves data from server'},
            {'skill': 'S9', 'text': 'CORS used for?',
             'options': ['Security', 'Performance', 'Styling', 'None'], 'answer': 'Security',
             'explanation': 'CORS controls cross-origin requests'},
            
            # S10: Security
            {'skill': 'S10', 'text': 'What prevents XSS attacks?',
             'options': ['Escaping HTML', 'Using libraries', 'Validating input', 'All'], 'answer': 'All',
             'explanation': 'Multiple approaches prevent XSS'},
            {'skill': 'S10', 'text': 'HTTPS provides?',
             'options': ['Speed', 'Encryption', 'Caching', 'Compression'], 'answer': 'Encryption',
             'explanation': 'HTTPS encrypts data in transit'}
        ]
    
    def _get_datascience_questions(self):
        return [
            # S1: Statistics
            {'skill': 'S1', 'text': 'What is standard deviation?',
             'options': ['Average', 'Spread of data', 'Range', 'Median'], 'answer': 'Spread of data',
             'explanation': 'Standard deviation measures data dispersion'},
            {'skill': 'S1', 'text': 'Normal distribution is also called?',
             'options': ['Uniform', 'Gaussian', 'Poisson', 'Binomial'], 'answer': 'Gaussian',
             'explanation': 'Gaussian distribution is bell-shaped'},
            
            # S2: NumPy & Pandas
            {'skill': 'S2', 'text': 'NumPy array is how many times faster than list?',
             'options': ['2x', '5x', '50x', 'Same'], 'answer': '50x',
             'explanation': 'NumPy arrays are optimized for numerical operations'},
            {'skill': 'S2', 'text': 'Pandas DataFrame columns are?',
             'options': ['Lists', 'Series', 'Tuples', 'Arrays'], 'answer': 'Series',
             'explanation': 'DataFrame columns are Pandas Series objects'},
            
            # S3: Data Visualization
            {'skill': 'S3', 'text': 'Best plot for distribution?',
             'options': ['Scatter', 'Histogram', 'Line', 'Pie'], 'answer': 'Histogram',
             'explanation': 'Histograms show data distribution'},
            {'skill': 'S3', 'text': 'Heatmap shows?',
             'options': ['Distribution', 'Correlation', 'Trends', 'Categories'], 'answer': 'Correlation',
             'explanation': 'Heatmaps visualize correlation matrices'},
            
            # S4: Data Cleaning
            {'skill': 'S4', 'text': 'How to handle missing values?',
             'options': ['Ignore', 'Drop rows', 'Impute', 'All valid'], 'answer': 'All valid',
             'explanation': 'Multiple strategies for missing values'},
            {'skill': 'S4', 'text': 'Outliers should be?',
             'options': ['Kept', 'Removed', 'Analyzed', 'All valid'], 'answer': 'All valid',
             'explanation': 'Approach depends on context'},
            
            # S5: Feature Engineering
            {'skill': 'S5', 'text': 'Scaling features is?',
             'options': ['Optional', 'Required for some models', 'Always harmful', 'Useless'], 'answer': 'Required for some models',
             'explanation': 'Distance-based models need feature scaling'},
            {'skill': 'S5', 'text': 'One-hot encoding is for?',
             'options': ['Numbers', 'Categorical data', 'Dates', 'Text'], 'answer': 'Categorical data',
             'explanation': 'One-hot encoding converts categories to binary vectors'},
            
            # S6: ML Basics
            {'skill': 'S6', 'text': 'Supervised learning has?',
             'options': ['Labels', 'No labels', 'Random data', 'Clusters'], 'answer': 'Labels',
             'explanation': 'Supervised learning uses labeled training data'},
            {'skill': 'S6', 'text': 'K-Means is?',
             'options': ['Classification', 'Regression', 'Clustering', 'Dimensionality'], 'answer': 'Clustering',
             'explanation': 'K-Means groups data into K clusters'},
            
            # S7: Model Evaluation
            {'skill': 'S7', 'text': 'Accuracy is misleading for?',
             'options': ['Balanced data', 'Imbalanced data', 'Regression', 'All'], 'answer': 'Imbalanced data',
             'explanation': 'Accuracy is biased when classes are imbalanced'},
            {'skill': 'S7', 'text': 'AUC-ROC measures?',
             'options': ['Accuracy', 'Precision', 'Classification performance', 'Speed'], 'answer': 'Classification performance',
             'explanation': 'ROC curve shows classification trade-offs'},
            
            # S8: Deep Learning
            {'skill': 'S8', 'text': 'Neural network layer purpose?',
             'options': ['Data cleaning', 'Feature transformation', 'Visualization', 'Storage'], 'answer': 'Feature transformation',
             'explanation': 'Layers transform features through neurons'},
            {'skill': 'S8', 'text': 'Backpropagation used for?',
             'options': ['Forward pass', 'Training', 'Prediction', 'Testing'], 'answer': 'Training',
             'explanation': 'Backpropagation updates weights during training'},
            
            # S9: Time Series
            {'skill': 'S9', 'text': 'Time series data has?',
             'options': ['No order', 'Temporal order', 'Random order', 'Spatial'], 'answer': 'Temporal order',
             'explanation': 'Time series has time-dependent structure'},
            {'skill': 'S9', 'text': 'ARIMA handles?',
             'options': ['Static', 'Non-stationary', 'Categorical', 'Images'], 'answer': 'Non-stationary',
             'explanation': 'ARIMA models non-stationary time series'},
            
            # S10: Big Data & Spark
            {'skill': 'S10', 'text': 'Spark is?',
             'options': ['Faster Hadoop', 'Python library', 'Distributed computing', 'None'], 'answer': 'Distributed computing',
             'explanation': 'Spark provides distributed data processing'},
            {'skill': 'S10', 'text': 'RDD is?',
             'options': ['Database', 'Resilient Distributed Dataset', 'Algorithm', 'Language'], 'answer': 'Resilient Distributed Dataset',
             'explanation': 'RDD is Spark\'s immutable distributed data structure'}
        ]
    
    def _get_cloud_questions(self):
        return [
            # S1: Cloud Basics
            {'skill': 'S1', 'text': 'Cloud computing provides?',
             'options': ['Hardware only', 'On-demand resources', 'Local storage', 'None'], 'answer': 'On-demand resources',
             'explanation': 'Cloud provides scalable on-demand services'},
            {'skill': 'S1', 'text': 'IaaS means?',
             'options': ['Software', 'Infrastructure as Service', 'Platform', 'All'], 'answer': 'Infrastructure as Service',
             'explanation': 'IaaS provides virtual computing resources'},
            
            # S2: AWS
            {'skill': 'S2', 'text': 'EC2 is AWS?',
             'options': ['Database', 'Virtual Machine', 'Storage', 'Messaging'], 'answer': 'Virtual Machine',
             'explanation': 'EC2 provides elastic cloud computing'},
            {'skill': 'S2', 'text': 'S3 is for?',
             'options': ['Computing', 'Database', 'Object storage', 'Networking'], 'answer': 'Object storage',
             'explanation': 'S3 stores unstructured objects'},
            
            # S3: Docker
            {'skill': 'S3', 'text': 'Docker container is?',
             'options': ['VM', 'Lightweight virtualization', 'Database', 'OS'], 'answer': 'Lightweight virtualization',
             'explanation': 'Containers are lightweight and isolated'},
            {'skill': 'S3', 'text': 'Dockerfile defines?',
             'options': ['VM specs', 'Container image', 'Network', 'Storage'], 'answer': 'Container image',
             'explanation': 'Dockerfile contains image instructions'},
            
            # S4: Kubernetes
            {'skill': 'S4', 'text': 'Kubernetes orchestrates?',
             'options': ['Databases', 'Containers', 'Networks', 'Firewalls'], 'answer': 'Containers',
             'explanation': 'Kubernetes manages container deployment and scaling'},
            {'skill': 'S4', 'text': 'Pod is?',
             'options': ['Docker image', 'Smallest deployable unit', 'Node', 'Cluster'], 'answer': 'Smallest deployable unit',
             'explanation': 'Pod is the smallest Kubernetes unit'},
            
            # S5: CI/CD
            {'skill': 'S5', 'text': 'CI/CD automates?',
             'options': ['Testing only', 'Build and deployment', 'Database', 'None'], 'answer': 'Build and deployment',
             'explanation': 'CI/CD automates integration and deployment'},
            {'skill': 'S5', 'text': 'Jenkins is for?',
             'options': ['Testing', 'CI/CD pipeline', 'Monitoring', 'Logging'], 'answer': 'CI/CD pipeline',
             'explanation': 'Jenkins orchestrates CI/CD workflows'},
            
            # S6: IaC
            {'skill': 'S6', 'text': 'Terraform manages?',
             'options': ['Code', 'Infrastructure', 'Tests', 'Logs'], 'answer': 'Infrastructure',
             'explanation': 'Terraform defines infrastructure as code'},
            {'skill': 'S6', 'text': 'IaC benefits include?',
             'options': ['Version control', 'Repeatability', 'Automation', 'All'], 'answer': 'All',
             'explanation': 'IaC provides multiple benefits'},
            
            # S7: Monitoring
            {'skill': 'S7', 'text': 'Prometheus collects?',
             'options': ['Logs', 'Metrics', 'Traces', 'Events'], 'answer': 'Metrics',
             'explanation': 'Prometheus scrapes time-series metrics'},
            {'skill': 'S7', 'text': 'Log aggregation helps?',
             'options': ['Performance', 'Debugging', 'Billing', 'None'], 'answer': 'Debugging',
             'explanation': 'Aggregated logs enable troubleshooting'},
            
            # S8: Security
            {'skill': 'S8', 'text': 'Zero-trust security assumes?',
             'options': ['All trust', 'No trust', 'Partial trust', 'Network trust'], 'answer': 'No trust',
             'explanation': 'Zero-trust verifies all access'},
            {'skill': 'S8', 'text': 'Encryption at-rest protects?',
             'options': ['In-transit', 'Stored data', 'Memory', 'CPU'], 'answer': 'Stored data',
             'explanation': 'At-rest encryption protects storage'},
            
            # S9: Networking
            {'skill': 'S9', 'text': 'VPC is?',
             'options': ['Database', 'Virtual private cloud', 'Container', 'Service'], 'answer': 'Virtual private cloud',
             'explanation': 'VPC provides isolated network environment'},
            {'skill': 'S9', 'text': 'Load balancer distributes?',
             'options': ['Data', 'Traffic', 'Code', 'Config'], 'answer': 'Traffic',
             'explanation': 'Load balancers distribute requests'},
            
            # S10: Cost Optimization
            {'skill': 'S10', 'text': 'Reserved instances reduce?',
             'options': ['Latency', 'Downtime', 'Cost', 'Security'], 'answer': 'Cost',
             'explanation': 'Reserved instances offer cost savings'},
            {'skill': 'S10', 'text': 'Auto-scaling helps?',
             'options': ['Reduce cost', 'Improve availability', 'Both', 'Neither'], 'answer': 'Both',
             'explanation': 'Scaling improves both cost and availability'}
        ]
    
    def _get_database_questions(self):
        return [
            # S1: SQL Fundamentals
            {'skill': 'S1', 'text': 'SELECT statement retrieves?',
             'options': ['Data', 'Schema', 'Functions', 'Databases'], 'answer': 'Data',
             'explanation': 'SELECT queries retrieve data from tables'},
            {'skill': 'S1', 'text': 'WHERE clause filters?',
             'options': ['Results', 'Tables', 'Columns', 'Databases'], 'answer': 'Results',
             'explanation': 'WHERE filters rows based on conditions'},
            
            # S2: Database Design
            {'skill': 'S2', 'text': 'Entity-relationship model is?',
             'options': ['Data type', 'Design concept', 'Query', 'Index'], 'answer': 'Design concept',
             'explanation': 'ER model represents database structure'},
            {'skill': 'S2', 'text': 'Primary key is?',
             'options': ['Foreign key', 'Unique identifier', 'Index', 'Column'], 'answer': 'Unique identifier',
             'explanation': 'Primary key uniquely identifies rows'},
            
            # S3: Normalization
            {'skill': 'S3', 'text': '1NF requires?',
             'options': ['Unique rows', 'Atomic values', 'No nulls', 'Keys'], 'answer': 'Atomic values',
             'explanation': 'First normal form ensures atomic values'},
            {'skill': 'S3', 'text': '3NF eliminates?',
             'options': ['Redundancy', 'Nulls', 'Keys', 'Indexes'], 'answer': 'Redundancy',
             'explanation': '3NF removes transitive dependencies'},
            
            # S4: Complex Queries
            {'skill': 'S4', 'text': 'JOIN combines?',
             'options': ['Rows', 'Columns', 'Tables', 'Databases'], 'answer': 'Tables',
             'explanation': 'JOIN combines data from multiple tables'},
            {'skill': 'S4', 'text': 'GROUP BY aggregates?',
             'options': ['Data', 'Rows', 'Values', 'Tables'], 'answer': 'Values',
             'explanation': 'GROUP BY groups rows for aggregation'},
            
            # S5: Indexing & Performance
            {'skill': 'S5', 'text': 'Index speeds up?',
             'options': ['Writes', 'Reads', 'Inserts', 'Deletes'], 'answer': 'Reads',
             'explanation': 'Indexes improve query performance'},
            {'skill': 'S5', 'text': 'B-tree index is used for?',
             'options': ['Text', 'Range queries', 'Unique', 'Composite'], 'answer': 'Range queries',
             'explanation': 'B-tree is efficient for range queries'},
            
            # S6: Transactions
            {'skill': 'S6', 'text': 'ACID means?',
             'options': ['Algorithm', 'Atomicity, Consistency, Isolation, Durability', 'Architecture', 'API'], 'answer': 'Atomicity, Consistency, Isolation, Durability',
             'explanation': 'ACID guarantees transaction properties'},
            {'skill': 'S6', 'text': 'Transaction rollback does?',
             'options': ['Repeats', 'Undoes changes', 'Commits', 'Locks'], 'answer': 'Undoes changes',
             'explanation': 'Rollback reverts uncommitted changes'},
            
            # S7: NoSQL
            {'skill': 'S7', 'text': 'MongoDB stores?',
             'options': ['Tables', 'JSON documents', 'Graphs', 'Columns'], 'answer': 'JSON documents',
             'explanation': 'MongoDB is document-oriented'},
            {'skill': 'S7', 'text': 'Redis is?',
             'options': ['Database', 'In-memory cache', 'Query language', 'Index'], 'answer': 'In-memory cache',
             'explanation': 'Redis provides fast in-memory storage'},
            
            # S8: Data Modeling
            {'skill': 'S8', 'text': 'Denormalization trades?',
             'options': ['Speed for space', 'Space for speed', 'Reads for writes', 'Consistency'], 'answer': 'Space for speed',
             'explanation': 'Denormalization improves query performance'},
            {'skill': 'S8', 'text': 'Star schema has?',
             'options': ['Single table', 'Fact and dimension tables', 'Hierarchy', 'None'], 'answer': 'Fact and dimension tables',
             'explanation': 'Star schema organizes data warehouse'},
            
            # S9: Backup & Recovery
            {'skill': 'S9', 'text': 'Full backup contains?',
             'options': ['Changes only', 'All data', 'Incremental', 'None'], 'answer': 'All data',
             'explanation': 'Full backup copies entire database'},
            {'skill': 'S9', 'text': 'WAL is for?',
             'options': ['Performance', 'Crash recovery', 'Indexing', 'Caching'], 'answer': 'Crash recovery',
             'explanation': 'Write-ahead log ensures durability'},
            
            # S10: Query Optimization
            {'skill': 'S10', 'text': 'Query plan explains?',
             'options': ['Schema', 'Execution strategy', 'Syntax', 'Performance'], 'answer': 'Execution strategy',
             'explanation': 'Query plan shows how database executes query'},
            {'skill': 'S10', 'text': 'Cardinality estimation helps?',
             'options': ['Parsing', 'Optimization', 'Caching', 'None'], 'answer': 'Optimization',
             'explanation': 'Cardinality helps choose optimal execution plan'}
        ]
    
    def insert_all_questions_to_db(self, db_path='skill_analyzer.db'):
        """Insert all questions into the database"""
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        
        question_id = 1
        for domain, questions in self.questions_data.items():
            for q in questions:
                cursor.execute('''
                    INSERT INTO questions 
                    (question_text, question_type, options, correct_answer, explanation,
                     skill_tag, subskill_tag, difficulty, time_estimate, language)
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                ''', (
                    q['text'],
                    'MCQ',
                    json.dumps(q['options']),
                    q['answer'],
                    q['explanation'],
                    q['skill'],
                    f"{q['skill']}.1",
                    random.randint(1, 5),
                    random.randint(30, 120),
                    domain
                ))
                question_id += 1
        
        conn.commit()
        conn.close()
        print(f"✅ Inserted {question_id - 1} questions into database")

# Helper function to initialize
def generate_and_load_dataset():
    """Generate and load comprehensive dataset"""
    import random
    generator = ComprehensiveDatasetGenerator()
    generator.insert_all_questions_to_db()

if __name__ == '__main__':
    generate_and_load_dataset()
