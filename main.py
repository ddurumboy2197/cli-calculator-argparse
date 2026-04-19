import argparse

def kalkulyator(a, b, operation):
    if operation == 'add':
        return a + b
    elif operation == 'sub':
        return a - b
    elif operation == 'mul':
        return a * b
    elif operation == 'div':
        if b != 0:
            return a / b
        else:
            return "Bo'lishda 0 ga bo'lish qilmaslik kerak!"
    else:
        return "To'g'ri amalni kiriting!"

def main():
    parser = argparse.ArgumentParser(description='CLI kalkulyator')
    parser.add_argument('--operation', type=str, help='To\'g\'ri amalni kiriting: add/sub/mul/div')
    parser.add_argument('--a', type=float, help='Birinchi son')
    parser.add_argument('--b', type=float, help='Ikkinchi son')
    args = parser.parse_args()

    if args.operation and args.a and args.b:
        print(kalkulyator(args.a, args.b, args.operation))
    else:
        parser.print_help()

if __name__ == "__main__":
    main()
