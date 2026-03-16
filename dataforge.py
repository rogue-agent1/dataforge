#!/usr/bin/env python3
"""dataforge - Generate realistic test data."""
import random, json, argparse, sys, time, csv, io, string, hashlib

FIRST = ['Emma','Liam','Olivia','Noah','Ava','James','Sophia','Oliver','Isabella','William',
         'Mia','Benjamin','Charlotte','Elijah','Amelia','Lucas','Harper','Mason','Evelyn','Logan']
LAST = ['Smith','Johnson','Williams','Brown','Jones','Garcia','Miller','Davis','Rodriguez','Martinez',
        'Hernandez','Lopez','Gonzalez','Wilson','Anderson','Thomas','Taylor','Moore','Jackson','Martin']
CITIES = ['New York','Los Angeles','Chicago','Houston','Phoenix','Philadelphia','San Antonio',
          'San Diego','Dallas','San Jose','Austin','Seattle','Denver','Boston','Portland']
STATES = ['CA','TX','NY','FL','IL','PA','OH','GA','NC','MI','NJ','VA','WA','AZ','MA']
STREETS = ['Main St','Oak Ave','Maple Dr','Cedar Ln','Elm St','Park Ave','1st St','2nd Ave','Broadway','Market St']
COMPANIES = ['Acme Corp','Globex','Initech','Umbrella','Cyberdyne','Tyrell','Soylent','Weyland','Oscorp','LexCorp']
PRODUCTS = ['Widget','Gadget','Doohickey','Thingamajig','Gizmo','Sprocket','Cog','Bolt','Gear','Spring']

def gen_user(i):
    first, last = random.choice(FIRST), random.choice(LAST)
    return {
        'id': i, 'first_name': first, 'last_name': last,
        'email': f"{first.lower()}.{last.lower()}{random.randint(1,99)}@{random.choice(['gmail.com','yahoo.com','outlook.com'])}",
        'age': random.randint(18,80), 'city': random.choice(CITIES), 'state': random.choice(STATES),
        'phone': f"+1{random.randint(200,999)}{random.randint(1000000,9999999)}",
        'created': time.strftime('%Y-%m-%d', time.localtime(time.time() - random.randint(0, 31536000))),
    }

def gen_order(i):
    return {
        'order_id': f"ORD-{i:06d}", 'user_id': random.randint(1, 1000),
        'product': random.choice(PRODUCTS), 'quantity': random.randint(1, 20),
        'price': round(random.uniform(5, 500), 2),
        'status': random.choice(['pending','processing','shipped','delivered','cancelled']),
        'date': time.strftime('%Y-%m-%d', time.localtime(time.time() - random.randint(0, 7776000))),
    }

def gen_log(i):
    levels = ['DEBUG','INFO','INFO','INFO','WARN','ERROR']
    msgs = ['Request processed','Connection established','Cache miss','Timeout reached',
            'Authentication failed','Rate limit exceeded','Database query slow','Health check passed']
    return {
        'timestamp': time.strftime('%Y-%m-%dT%H:%M:%S', time.localtime(time.time() - random.randint(0, 86400))),
        'level': random.choice(levels), 'message': random.choice(msgs),
        'service': random.choice(['api','auth','db','cache','worker']),
        'request_id': hashlib.md5(str(random.random()).encode()).hexdigest()[:12],
    }

GENERATORS = {'users': gen_user, 'orders': gen_order, 'logs': gen_log}

def main():
    p = argparse.ArgumentParser(description='Test data generator')
    p.add_argument('type', choices=list(GENERATORS.keys()), help='Data type')
    p.add_argument('-n', '--count', type=int, default=10)
    p.add_argument('-f', '--format', choices=['json','csv','jsonl'], default='json')
    p.add_argument('-o', '--output', help='Output file')
    p.add_argument('--seed', type=int, help='Random seed')
    args = p.parse_args()

    if args.seed: random.seed(args.seed)
    gen = GENERATORS[args.type]
    data = [gen(i+1) for i in range(args.count)]

    if args.format == 'json':
        output = json.dumps(data, indent=2)
    elif args.format == 'jsonl':
        output = '\n'.join(json.dumps(d) for d in data)
    elif args.format == 'csv':
        buf = io.StringIO()
        w = csv.DictWriter(buf, fieldnames=data[0].keys())
        w.writeheader(); w.writerows(data)
        output = buf.getvalue()

    if args.output:
        with open(args.output, 'w') as f: f.write(output)
        print(f"Generated {args.count} {args.type} to {args.output}")
    else:
        print(output)

if __name__ == '__main__':
    main()
