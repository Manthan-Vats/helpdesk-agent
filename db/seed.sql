CREATE TABLE employees (
    id TEXT PRIMARY KEY,
    name TEXT NOT NULL,
    email TEXT NOT NULL,
    phone TEXT NOT NULL,
    department TEXT NOT NULL,
    manager_id TEXT
);

CREATE TABLE leave_balances (
    employee_id TEXT REFERENCES employees(id),
    leave_type TEXT NOT NULL,
    total_days INT NOT NULL,
    used_days INT NOT NULL,
    PRIMARY KEY (employee_id, leave_type)
);

CREATE TABLE it_tickets (
    id SERIAL PRIMARY KEY,
    employee_id TEXT REFERENCES employees(id),
    title TEXT NOT NULL,
    status TEXT NOT NULL,
    created_on DATE NOT NULL
);

CREATE TABLE assets (
    tag TEXT PRIMARY KEY,
    employee_id TEXT REFERENCES employees(id),
    kind TEXT NOT NULL,
    model TEXT NOT NULL,
    issued_on DATE NOT NULL
);

-- all fake data
INSERT INTO employees VALUES
('E101', 'Asha Kapoor',   'asha.kapoor@acme.test',   '+91 90000 10101', 'Engineering', NULL),
('E102', 'Rohan Mehta',   'rohan.mehta@acme.test',   '+91 90000 10102', 'Engineering', 'E101'),
('E103', 'Neha Iyer',     'neha.iyer@acme.test',     '+91 90000 10103', 'Engineering', 'E101'),
('E104', 'Karan Singh',   'karan.singh@acme.test',   '+91 90000 10104', 'Sales',       NULL),
('E105', 'Priya Nair',    'priya.nair@acme.test',    '+91 90000 10105', 'Sales',       'E104'),
('E106', 'Vikram Rao',    'vikram.rao@acme.test',    '+91 90000 10106', 'HR',          NULL),
('E107', 'Sara Thomas',   'sara.thomas@acme.test',   '+91 90000 10107', 'HR',          'E106'),
('E108', 'Arjun Das',     'arjun.das@acme.test',     '+91 90000 10108', 'IT',          NULL),
('E109', 'Meera Joshi',   'meera.joshi@acme.test',   '+91 90000 10109', 'IT',          'E108'),
('E110', 'Dev Malhotra',  'dev.malhotra@acme.test',  '+91 90000 10110', 'Finance',     NULL);

INSERT INTO leave_balances VALUES
('E101','casual',12,4), ('E101','sick',10,1), ('E101','earned',18,6),
('E102','casual',12,9), ('E102','sick',10,2), ('E102','earned',18,3),
('E103','casual',12,2), ('E103','sick',10,0), ('E103','earned',18,10),
('E104','casual',12,12),('E104','sick',10,5), ('E104','earned',18,1),
('E105','casual',12,6), ('E105','sick',10,3), ('E105','earned',18,8),
('E106','casual',12,1), ('E106','sick',10,1), ('E106','earned',18,0),
('E107','casual',12,7), ('E107','sick',10,4), ('E107','earned',18,12),
('E108','casual',12,3), ('E108','sick',10,2), ('E108','earned',18,5),
('E109','casual',12,10),('E109','sick',10,6), ('E109','earned',18,2),
('E110','casual',12,0), ('E110','sick',10,0), ('E110','earned',18,4);

INSERT INTO it_tickets (employee_id, title, status, created_on) VALUES
('E102', 'VPN disconnects every hour', 'open', '2026-12-01'),
('E102', 'Need access to staging DB', 'closed', '2026-11-12'),
('E103', 'Laptop battery swelling', 'in_progress', '2026-12-05'),
('E105', 'Outlook not syncing on phone', 'open', '2026-12-09'),
('E107', 'Password reset for payroll portal', 'closed', '2026-10-30'),
('E109', 'Monitor flickering', 'open', '2026-12-10'),
('E110', 'Install Excel add-in', 'in_progress', '2026-12-08');

INSERT INTO assets VALUES
('LT-2001', 'E101', 'laptop',  'ThinkPad T14',     '2024-04-01'),
('LT-2002', 'E102', 'laptop',  'MacBook Air M2',   '2025-01-15'),
('LT-2003', 'E103', 'laptop',  'ThinkPad T14',     '2023-07-20'),
('LT-2004', 'E104', 'laptop',  'Dell Latitude 5440','2024-09-02'),
('LT-2005', 'E105', 'laptop',  'Dell Latitude 5440','2025-03-11'),
('LT-2006', 'E106', 'laptop',  'HP EliteBook 840', '2022-11-05'),
('LT-2007', 'E107', 'laptop',  'HP EliteBook 840', '2024-02-14'),
('LT-2008', 'E108', 'laptop',  'MacBook Pro M3',   '2025-06-01'),
('LT-2009', 'E109', 'laptop',  'ThinkPad X1',      '2024-12-12'),
('LT-2010', 'E110', 'laptop',  'Dell Latitude 5440','2023-05-30'),
('MN-3001', 'E102', 'monitor', 'Dell P2422H',      '2025-01-15'),
('MN-3002', 'E109', 'monitor', 'LG 27UL500',       '2024-12-12'),
('PH-4001', 'E104', 'phone',   'Pixel 8',          '2024-09-02');
