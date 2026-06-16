import json
from datetime import datetime

# Mock employee data
employees = [
    {
        "id": 1,
        "name": "Rajesh Kumar",
        "email": "rajesh.kumar@company.com",
        "department": "Engineering",
        "position": "Senior Developer",
        "salary": 85000,
        "joining_date": "2021-03-15"
    },
    {
        "id": 2,
        "name": "Priya Singh",
        "email": "priya.singh@company.com",
        "department": "Product",
        "position": "Product Manager",
        "salary": 78000,
        "joining_date": "2022-01-20"
    },
    {
        "id": 3,
        "name": "Amit Patel",
        "email": "amit.patel@company.com",
        "department": "Engineering",
        "position": "Junior Developer",
        "salary": 45000,
        "joining_date": "2023-06-10"
    },
    {
        "id": 4,
        "name": "Neha Gupta",
        "email": "neha.gupta@company.com",
        "department": "HR",
        "position": "HR Specialist",
        "salary": 52000,
        "joining_date": "2022-09-05"
    },
    {
        "id": 5,
        "name": "Vikram Malhotra",
        "email": "vikram.malhotra@company.com",
        "department": "Sales",
        "position": "Sales Executive",
        "salary": 55000,
        "joining_date": "2021-11-12"
    }
]

html_content = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Employee Details Portal</title>
    <style>
        * {{
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }}

        body {{
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
            padding: 20px;
        }}

        .container {{
            max-width: 1200px;
            margin: 0 auto;
        }}

        .header {{
            text-align: center;
            color: white;
            margin-bottom: 40px;
            padding: 20px;
        }}

        .header h1 {{
            font-size: 2.5em;
            margin-bottom: 10px;
        }}

        .header p {{
            font-size: 1.1em;
            opacity: 0.9;
        }}

        .search-section {{
            margin-bottom: 30px;
            display: flex;
            gap: 10px;
            flex-wrap: wrap;
            justify-content: center;
        }}

        .search-input {{
            padding: 12px 20px;
            font-size: 1em;
            border: none;
            border-radius: 8px;
            width: 300px;
            max-width: 100%;
        }}

        .filter-select {{
            padding: 12px 20px;
            font-size: 1em;
            border: none;
            border-radius: 8px;
            background-color: white;
            cursor: pointer;
        }}

        .employees-grid {{
            display: grid;
            grid-template-columns: repeat(auto-fill, minmax(300px, 1fr));
            gap: 20px;
            margin-bottom: 40px;
        }}

        .employee-card {{
            background: white;
            border-radius: 12px;
            padding: 25px;
            box-shadow: 0 10px 30px rgba(0, 0, 0, 0.2);
            transition: transform 0.3s ease, box-shadow 0.3s ease;
        }}

        .employee-card:hover {{
            transform: translateY(-5px);
            box-shadow: 0 15px 40px rgba(0, 0, 0, 0.3);
        }}

        .employee-card h3 {{
            color: #667eea;
            margin-bottom: 15px;
            font-size: 1.3em;
        }}

        .employee-info {{
            margin-bottom: 10px;
            line-height: 1.6;
            color: #333;
        }}

        .employee-info strong {{
            color: #555;
            display: inline-block;
            width: 100px;
        }}

        .employee-info a {{
            color: #667eea;
            text-decoration: none;
        }}

        .employee-info a:hover {{
            text-decoration: underline;
        }}

        .badge {{
            display: inline-block;
            background-color: #667eea;
            color: white;
            padding: 5px 12px;
            border-radius: 20px;
            font-size: 0.85em;
            margin-top: 10px;
        }}

        .badge.department {{
            background-color: #764ba2;
        }}

        .badge.salary {{
            background-color: #20c997;
        }}

        .stats {{
            background: white;
            border-radius: 12px;
            padding: 20px;
            margin-bottom: 30px;
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(150px, 1fr));
            gap: 15px;
            text-align: center;
        }}

        .stat-item {{
            padding: 15px;
        }}

        .stat-item h4 {{
            color: #667eea;
            font-size: 1.5em;
            margin-bottom: 5px;
        }}

        .stat-item p {{
            color: #666;
            font-size: 0.9em;
        }}

        .footer {{
            text-align: center;
            color: white;
            padding: 20px;
            opacity: 0.8;
            font-size: 0.9em;
        }}

        .no-results {{
            text-align: center;
            color: white;
            font-size: 1.1em;
            padding: 40px;
        }}

        @media (max-width: 768px) {{
            .header h1 {{
                font-size: 1.8em;
            }}

            .search-input {{
                width: 100%;
            }}

            .employees-grid {{
                grid-template-columns: 1fr;
            }}
        }}
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>👥 Employee Details Portal</h1>
            <p>Manage and view employee information</p>
        </div>

        <div class="stats">
            <div class="stat-item">
                <h4 id="totalCount">5</h4>
                <p>Total Employees</p>
            </div>
            <div class="stat-item">
                <h4 id="deptCount">0</h4>
                <p>Departments</p>
            </div>
            <div class="stat-item">
                <h4 id="avgSalary">0</h4>
                <p>Avg Salary</p>
            </div>
        </div>

        <div class="search-section">
            <input 
                type="text" 
                id="searchInput" 
                class="search-input" 
                placeholder="Search by name or email..."
            >
            <select id="deptFilter" class="filter-select">
                <option value="">All Departments</option>
            </select>
        </div>

        <div id="employeesContainer" class="employees-grid"></div>

        <div class="footer">
            <p>Generated on {datetime.now().strftime('%Y-%m-%d %H:%M:%S')} | Employee Portal v1.0</p>
        </div>
    </div>

    <script>
        const employeeData = {json.dumps(employees)};

        function renderEmployees(data) {{
            const container = document.getElementById('employeesContainer');
            container.innerHTML = '';

            if (data.length === 0) {{
                container.innerHTML = '<div class="no-results">No employees found matching your search.</div>';
                return;
            }}

            data.forEach(emp => {{
                const card = document.createElement('div');
                card.className = 'employee-card';
                card.innerHTML = `
                    <h3>${{emp.name}}</h3>
                    <div class="employee-info">
                        <strong>Email:</strong> <a href="mailto:${{emp.email}}">${{emp.email}}</a>
                    </div>
                    <div class="employee-info">
                        <strong>Department:</strong> ${{emp.department}}
                    </div>
                    <div class="employee-info">
                        <strong>Position:</strong> ${{emp.position}}
                    </div>
                    <div class="employee-info">
                        <strong>Salary:</strong> ₹${{emp.salary.toLocaleString()}}
                    </div>
                    <div class="employee-info">
                        <strong>Joined:</strong> ${{new Date(emp.joining_date).toLocaleDateString()}}
                    </div>
                    <span class="badge department">${{emp.department}}</span>
                    <span class="badge salary">₹${{emp.salary.toLocaleString()}}</span>
                `;
                container.appendChild(card);
            }});
        }}

        function filterEmployees() {{
            const searchTerm = document.getElementById('searchInput').value.toLowerCase();
            const deptFilter = document.getElementById('deptFilter').value;

            const filtered = employeeData.filter(emp => {{
                const matchesSearch = emp.name.toLowerCase().includes(searchTerm) || 
                                     emp.email.toLowerCase().includes(searchTerm);
                const matchesDept = deptFilter === '' || emp.department === deptFilter;
                return matchesSearch && matchesDept;
            }});

            renderEmployees(filtered);
        }}

        function populateDepartments() {{
            const depts = [...new Set(employeeData.map(e => e.department))];
            const select = document.getElementById('deptFilter');
            depts.forEach(dept => {{
                const option = document.createElement('option');
                option.value = dept;
                option.textContent = dept;
                select.appendChild(option);
            }});
        }}

        function updateStats() {{
            document.getElementById('totalCount').textContent = employeeData.length;
            const depts = new Set(employeeData.map(e => e.department));
            document.getElementById('deptCount').textContent = depts.size;
            const avgSalary = Math.round(employeeData.reduce((sum, e) => sum + e.salary, 0) / employeeData.length);
            document.getElementById('avgSalary').textContent = '₹' + avgSalary.toLocaleString();
        }}

        document.getElementById('searchInput').addEventListener('input', filterEmployees);
        document.getElementById('deptFilter').addEventListener('change', filterEmployees);

        populateDepartments();
        updateStats();
        renderEmployees(employeeData);
    </script>
</body>
</html>
"""

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html_content)

print("✅ Generated index.html successfully!")
print(f"📊 Total employees added: {len(employees)}")
