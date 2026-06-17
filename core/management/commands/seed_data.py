import random
from datetime import timedelta

from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand, CommandError
from django.utils import timezone
from faker import Faker

from core.models import (
    Advocate,
    Case,
    CaseAdvocate,
    CaseClient, 
    CaseType,
    Client,
    ClientSide,
    Court,
    Expense,
    ExpenseType,
    Hearing,
    Payment,
    PoliceStation,
)

fake = Faker('en_IN')

User = get_user_model()

def indian_mobile():
    prefix = random.choices(['9', '8', '7', '6'], weights=[40, 30, 20, 10])[0]

    return prefix + fake.unique.numerify('#########')


class Command(BaseCommand):
    help = 'Generate realistic dummy data for LCMS'

    def add_arguments(self, parser):
        parser.add_argument(
            "--username",
            type=str,
            required=True,
            help="Username for which seed data will be created",
        )
        
        parser.add_argument(
            '--clients',
            type=int,
            default=50,
        )

        parser.add_argument(
            '--cases',
            type=int,
            default=100,
        )

        parser.add_argument(
            '--flush',
            action='store_true',
            help='Delete existing data before seeding',
        )

    def handle(self, *args, **options):
        try:
            self.user = User.objects.get(
                username=options["username"]
            )
        except User.DoesNotExist:
            raise CommandError(
                f"User '{options['username']}' does not exist."
            )
        
        if options['flush']:
            self.stdout.write('Deleting existing data...')

            Payment.objects.filter(user=self.user).delete()
            Expense.objects.filter(user=self.user).delete()
            Hearing.objects.filter(user=self.user).delete()

            Case.objects.filter(user=self.user).delete()

            Client.objects.filter(user=self.user).delete()
            Advocate.objects.filter(user=self.user).delete()

            ExpenseType.objects.filter(user=self.user).delete()
            PoliceStation.objects.filter(user=self.user).delete()
            ClientSide.objects.filter(user=self.user).delete()
            CaseType.objects.filter(user=self.user).delete()
            Court.objects.filter(user=self.user).delete()

        username = options["username"]
        self.user = User.objects.get(username=username)

        clients_count = options['clients']
        cases_count = options['cases']

        self.stdout.write(self.style.SUCCESS('Creating master data...'))

        courts = self.create_courts()
        case_types = self.create_case_types()
        client_sides = self.create_client_sides()
        police_stations = self.create_police_stations()
        expense_types = self.create_expense_types()

        advocates = self.create_advocates()
        clients = self.create_clients(clients_count)

        self.stdout.write(self.style.SUCCESS('Creating cases...'))

        for i in range(1, cases_count + 1):
            case = self.create_case(
                index=i,
                clients=clients,
                advocates=advocates,
                courts=courts,
                case_types=case_types,
                client_sides=client_sides,
                police_stations=police_stations,
            )

            hearings = self.create_hearings(case)
            self.create_payments(case, hearings)
            self.create_expenses(case, expense_types)

        self.stdout.write(
            self.style.SUCCESS(
                f'Successfully created {clients_count} clients and {cases_count} cases.'
            )
        )

    # ------------------------------------------------------------------
    # MASTER DATA
    # ------------------------------------------------------------------

    def create_courts(self):
        data = [
            'District Court Gautam Buddha Nagar',
            'Family Court Noida',
            'Civil Court Greater Noida',
            'Allahabad High Court',
            'District Court Ghaziabad',
        ]

        objs = []
        for name in data:
            obj, _ = Court.objects.get_or_create(
                        user=self.user,
                        name=name,
                    )
            objs.append(obj)

        return objs

    def create_case_types(self):
        data = [
            'Civil Suit',
            'Criminal Case',
            'Bail Application',
            'Consumer Complaint',
            'Property Dispute',
            'Cheque Bounce',
            'Divorce Petition',
            'Motor Accident Claim',
            'Writ Petition',
        ]

        objs = []
        for name in data:
            obj, _ = CaseType.objects.get_or_create(
                        user=self.user,
                        name=name,
                    )
            objs.append(obj)

        return objs

    def create_client_sides(self):
        data = [
            'Plaintiff',
            'Defendant',
            'Petitioner',
            'Respondent',
            'Complainant',
            'Accused',
        ]

        objs = []
        for name in data:
            obj, _ = ClientSide.objects.get_or_create(
                        user=self.user,
                        name=name,
                    )
            objs.append(obj)

        return objs

    def create_police_stations(self):
        data = [
            'Sector 20 Noida',
            'Sector 39 Noida',
            'Knowledge Park',
            'Beta 2 Greater Noida',
            'Surajpur',
            'Bisrakh',
        ]

        objs = []
        for name in data:
            obj, _ = PoliceStation.objects.get_or_create(
                        user=self.user,
                        name=name,
                    )
            objs.append(obj)

        return objs

    def create_expense_types(self):
        data = [
            'Court Fee',
            'Travel',
            'Photocopy',
            'Documentation',
            'Stamp Paper',
            'Filing Charges',
        ]

        objs = []
        for name in data:
            obj, _ = ExpenseType.objects.get_or_create(
                        user=self.user,
                        name=name,
                    )
            objs.append(obj)

        return objs

    # ------------------------------------------------------------------
    # ADVOCATES
    # ------------------------------------------------------------------

    def create_advocates(self):
        advocates = []

        if Advocate.objects.exists():
            return list(Advocate.objects.all())

        for _ in range(10):
            advocates.append(
                Advocate.objects.create(
                    user=self.user,
                    name=f'Adv. {fake.name()}',
                    phone=indian_mobile(),
                    email=fake.unique.email(),
                    address=fake.address(),
                )
            )

        return advocates

    # ------------------------------------------------------------------
    # CLIENTS
    # ------------------------------------------------------------------

    def create_clients(self, count):
        clients = []

        for _ in range(count):
            clients.append(
                Client.objects.create(
                    user=self.user,
                    name=fake.name(),
                    phone=indian_mobile(),
                    email=fake.unique.email(),
                    address=fake.address(),
                    referred_person=random.choice(
                        [
                            '',
                            '',
                            fake.name(),
                        ]
                    ),
                )
            )

        return clients

    # ------------------------------------------------------------------
    # CASES
    # ------------------------------------------------------------------

    def create_case(
        self,
        index,
        clients,
        advocates,
        courts,
        case_types,
        client_sides,
        police_stations,
    ):
        filing_date = fake.date_between(
            start_date='-3y',
            end_date='today',
        )

        case_type = random.choice(case_types)

        sections = {
            'Cheque Bounce': 'NI Act 138',
            'Criminal Case': 'IPC 420',
            'Divorce Petition': 'HMA 13',
            'Property Dispute': 'Transfer of Property Act',
            'Consumer Complaint': 'Consumer Protection Act',
        }

        year = timezone.now().year

        case_number = f'CASE-{year}-{index:06d}'

        cnr_number = f'UPGB{fake.unique.random_number(digits=12)}'

        file_name = f'FILE-{year}-{index:06d}'

        fir_number = None

        if random.random() < 0.70:
            fir_number = f'FIR-{year}-{fake.unique.random_number(digits=8)}'

        billing_type = random.choice(
            [
                'fixed',
                'per_hearing',
                'mixed',
            ]
        )

        status = random.choices(
            ['active', 'decided', 'abandoned'],
            weights=[70, 20, 10],
        )[0]

        case = Case.objects.create(
            user=self.user,
            court=random.choice(courts),
            case_type=case_type,
            client_side=random.choice(client_sides),
            police_station=random.choice(police_stations),
            filing_date=filing_date,
            status=status,
            case_number=case_number,
            cnr_number=cnr_number,
            file_name=file_name,
            fir_number=fir_number,
            under_section=sections.get(case_type.name, ''),
            opposing_party_name=fake.name(),
            opposing_counsel_name=f'Adv. {fake.name()}',
            opposing_counsel_phone=indian_mobile(),
            notes=fake.paragraph(),
            billing_type=billing_type,
            fixed_amount=random.choice(
                [
                    25000,
                    50000,
                    75000,
                    100000,
                ]
            ),
            per_hearing_amount=random.choice(
                [
                    1000,
                    2000,
                    3000,
                    5000,
                ]
            ),
        )

        CaseClient.objects.create(
            case=case,
            client=random.choice(clients),
            is_primary=True,
        )

        CaseAdvocate.objects.create(
            case=case,
            advocate=random.choice(advocates),
            is_primary=True,
        )

        return case


    # ------------------------------------------------------------------
    # HEARINGS
    # ------------------------------------------------------------------

    def create_hearings(self, case):
        hearings = []

        hearing_count = random.randint(1, 6)

        current_date = case.filing_date

        purpose_flow = [
            'filing',
            'admission',
            'framing',
            'evidence',
            'arguments',
            'order',
            'judgment',
        ]

        for i in range(hearing_count):
            current_date += timedelta(days=random.randint(20, 60))

            next_date = current_date + timedelta(days=random.randint(15, 45))

            purpose = purpose_flow[min(i, len(purpose_flow) - 1)]

            hearing = Hearing.objects.create(
                user=self.user,
                case=case,
                hearing_date=current_date,
                purpose=purpose,
                next_date=next_date,
                next_purpose=random.choice(
                    [
                        'Evidence',
                        'Arguments',
                        'Order',
                        'Judgment',
                    ]
                ),
                attendance=random.choice(
                    [
                        'present',
                        'present',
                        'present',
                        'adj_court',
                        'adj_party',
                    ]
                ),
            )

            hearings.append(hearing)

        return hearings

    # ------------------------------------------------------------------
    # PAYMENTS
    # ------------------------------------------------------------------

    def create_payments(self, case, hearings):
        payment_count = random.randint(1, 5)

        for _ in range(payment_count):
            linked_hearing = None

            if case.billing_type == 'per_hearing' and hearings:
                linked_hearing = random.choice(hearings)

            Payment.objects.create(
                user=self.user,
                case=case,
                hearing=linked_hearing,
                payment_date=fake.date_between(
                    start_date=case.filing_date,
                    end_date='today',
                ),
                amount=random.choice(
                    [
                        5000,
                        10000,
                        15000,
                        25000,
                        50000,
                    ]
                ),
                payment_mode=random.choice(
                    [
                        'cash',
                        'upi',
                        'bank',
                        'cheque',
                    ]
                ),
                reference_number=str(
                    random.randint(
                        1000000000,
                        9999999999,
                    )
                ),
                notes=fake.sentence(),
            )

    # ------------------------------------------------------------------
    # EXPENSES
    # ------------------------------------------------------------------

    def create_expenses(self, case, expense_types):
        expense_count = random.randint(1, 4)

        for _ in range(expense_count):
            Expense.objects.create(
                user=self.user,
                case=case,
                expense_type=random.choice(expense_types),
                amount=random.randint(
                    200,
                    5000,
                ),
                expense_date=fake.date_between(
                    start_date=case.filing_date,
                    end_date='today',
                ),
                description=fake.sentence(),
                is_reimbursable=random.choice([True, True, True, False]),
            )
