from datetime import date
from db import get_session, Base, engine
from models import Department, Doctor, DoctorSchedule, Patient, Appointment


def seed_database():
    Base.metadata.drop_all(engine)
    Base.metadata.create_all(engine)

    with get_session() as session:
        departments = [
            Department(
                name="Cardiology",
                floor_number=3,
                head_doctor_name="Dr. Sarah Cohen",
                phone_ext="301",
            ),
            Department(
                name="Neurology",
                floor_number=4,
                head_doctor_name="Dr. Amit Levy",
                phone_ext="401",
            ),
            Department(
                name="Orthopedics",
                floor_number=2,
                head_doctor_name="Dr. Maya Rosenberg",
                phone_ext="201",
            ),
            Department(
                name="Pediatrics",
                floor_number=1,
                head_doctor_name="Dr. Yael Mizrahi",
                phone_ext="101",
            ),
            Department(
                name="Emergency",
                floor_number=0,
                head_doctor_name="Dr. Omer Shapira",
                phone_ext="911",
            ),
        ]
        session.add_all(departments)
        session.flush()

        print("  ✅ 5 departments created")

        doctors = [
            Doctor(
                first_name="Sarah",
                last_name="Cohen",
                email="sarah.cohen@med.co.il",
                department_id=1,
                specialization="Heart Surgery",
                years_experience=15,
                license_number="MD-10001",
            ),
            Doctor(
                first_name="Amit",
                last_name="Levy",
                email="amit.levy@med.co.il",
                department_id=2,
                specialization="Brain Imaging",
                years_experience=12,
                license_number="MD-10002",
            ),
            Doctor(
                first_name="Maya",
                last_name="Rosenberg",
                email="maya.r@med.co.il",
                department_id=3,
                specialization="Joint Replacement",
                years_experience=10,
                license_number="MD-10003",
            ),
            Doctor(
                first_name="Yael",
                last_name="Mizrahi",
                email="yael.m@med.co.il",
                department_id=4,
                specialization="Child Development",
                years_experience=8,
                license_number="MD-10004",
            ),
            Doctor(
                first_name="Omer",
                last_name="Shapira",
                email="omer.s@med.co.il",
                department_id=5,
                specialization="Trauma",
                years_experience=20,
                license_number="MD-10005",
            ),
            Doctor(
                first_name="Noa",
                last_name="Friedman",
                email="noa.f@med.co.il",
                department_id=1,
                specialization="Interventional Cardiology",
                years_experience=7,
                license_number="MD-10006",
            ),
            Doctor(
                first_name="Daniel",
                last_name="Peretz",
                email="daniel.p@med.co.il",
                department_id=2,
                specialization="Epilepsy",
                years_experience=9,
                license_number="MD-10007",
            ),
            Doctor(
                first_name="Tamar",
                last_name="Goldstein",
                email="tamar.g@med.co.il",
                department_id=3,
                specialization="Sports Medicine",
                years_experience=6,
                license_number="MD-10008",
            ),
            Doctor(
                first_name="Eitan",
                last_name="Bar",
                email="eitan.b@med.co.il",
                department_id=4,
                specialization="Neonatal Care",
                years_experience=11,
                license_number="MD-10009",
            ),
            Doctor(
                first_name="Lior",
                last_name="Katz",
                email="lior.k@med.co.il",
                department_id=5,
                specialization="Emergency Medicine",
                years_experience=5,
                license_number="MD-10010",
            ),
        ]
        session.add_all(doctors)
        session.flush()

        print("  ✅ 10 doctors created")

        # ── DOCTOR SCHEDULES (10 rows — one per doctor) ──
        schedules = [
            DoctorSchedule(
                doctor_id=1,
                available_days="Sun,Mon,Tue,Wed",
                shift="morning",
                max_patients_per_day=15,
                office_number="301A",
                accepts_walk_ins=False,
            ),
            DoctorSchedule(
                doctor_id=2,
                available_days="Sun,Mon,Tue,Thu",
                shift="morning",
                max_patients_per_day=12,
                office_number="402B",
                accepts_walk_ins=False,
            ),
            DoctorSchedule(
                doctor_id=3,
                available_days="Sun,Tue,Wed,Thu",
                shift="evening",
                max_patients_per_day=18,
                office_number="205A",
                accepts_walk_ins=True,
            ),
            DoctorSchedule(
                doctor_id=4,
                available_days="Mon,Tue,Wed,Thu",
                shift="morning",
                max_patients_per_day=25,
                office_number="110C",
                accepts_walk_ins=True,
            ),
            DoctorSchedule(
                doctor_id=5,
                available_days="Sun,Mon,Tue,Wed,Thu",
                shift="night",
                max_patients_per_day=30,
                office_number="ER-1",
                accepts_walk_ins=True,
            ),
            DoctorSchedule(
                doctor_id=6,
                available_days="Sun,Wed,Thu",
                shift="evening",
                max_patients_per_day=10,
                office_number="302B",
                accepts_walk_ins=False,
            ),
            DoctorSchedule(
                doctor_id=7,
                available_days="Mon,Tue,Thu",
                shift="morning",
                max_patients_per_day=14,
                office_number="403A",
                accepts_walk_ins=False,
            ),
            DoctorSchedule(
                doctor_id=8,
                available_days="Sun,Mon,Wed",
                shift="evening",
                max_patients_per_day=20,
                office_number="206B",
                accepts_walk_ins=True,
            ),
            DoctorSchedule(
                doctor_id=9,
                available_days="Tue,Wed,Thu",
                shift="morning",
                max_patients_per_day=22,
                office_number="112A",
                accepts_walk_ins=True,
            ),
            DoctorSchedule(
                doctor_id=10,
                available_days="Sun,Mon,Tue,Wed,Thu",
                shift="night",
                max_patients_per_day=35,
                office_number="ER-2",
                accepts_walk_ins=True,
            ),
        ]
        session.add_all(schedules)

        print("  ✅ 10 schedules created")

        # ── PATIENTS (15 rows) ──
        patients = [
            Patient(
                first_name="David",
                last_name="Abramov",
                id_number="200100001",
                birth_date=date(1985, 3, 15),
                phone="050-1234567",
                blood_type="A+",
                emergency_contact="Ruth Abramov 050-7654321",
            ),
            Patient(
                first_name="Miriam",
                last_name="Hassan",
                id_number="200200002",
                birth_date=date(1990, 7, 22),
                phone="052-2345678",
                blood_type="B+",
                emergency_contact="Ali Hassan 052-8765432",
            ),
            Patient(
                first_name="Yonatan",
                last_name="Segal",
                id_number="200300003",
                birth_date=date(1978, 11, 8),
                phone="054-3456789",
                blood_type="O-",
                emergency_contact="Shira Segal 054-9876543",
            ),
            Patient(
                first_name="Noa",
                last_name="Barak",
                id_number="200400004",
                birth_date=date(2015, 1, 30),
                phone="050-4567890",
                blood_type="AB+",
                emergency_contact="Dina Barak 050-0987654",
            ),
            Patient(
                first_name="Erez",
                last_name="Navon",
                id_number="200500005",
                birth_date=date(1965, 5, 12),
                phone="053-5678901",
                blood_type="A-",
                emergency_contact="Lea Navon 053-1098765",
            ),
            Patient(
                first_name="Shira",
                last_name="Dayan",
                id_number="200600006",
                birth_date=date(1995, 9, 3),
                phone="058-6789012",
                blood_type="O+",
                emergency_contact="Moshe Dayan 058-2109876",
            ),
            Patient(
                first_name="Alon",
                last_name="Berkovich",
                id_number="200700007",
                birth_date=date(2000, 12, 18),
                phone="050-7890123",
                blood_type="B-",
                emergency_contact="Gila Berkovich 050-3210987",
            ),
            Patient(
                first_name="Roni",
                last_name="Stein",
                id_number="200800008",
                birth_date=date(1988, 4, 25),
                phone="052-8901234",
                blood_type="A+",
                emergency_contact="Tal Stein 052-4321098",
            ),
            Patient(
                first_name="Gal",
                last_name="Avraham",
                id_number="200900009",
                birth_date=date(1972, 8, 7),
                phone="054-9012345",
                blood_type="O+",
                emergency_contact="Michal Avraham 054-5432109",
            ),
            Patient(
                first_name="Ori",
                last_name="Levi",
                id_number="201000010",
                birth_date=date(2018, 6, 14),
                phone="050-0123456",
                blood_type="AB-",
                emergency_contact="Dana Levi 050-6543210",
            ),
            Patient(
                first_name="Tomer",
                last_name="Klein",
                id_number="201100011",
                birth_date=date(1982, 2, 28),
                phone="053-1234509",
                blood_type="B+",
                emergency_contact="Hila Klein 053-9054321",
            ),
            Patient(
                first_name="Liora",
                last_name="Chen",
                id_number="201200012",
                birth_date=date(1998, 10, 11),
                phone="058-2345610",
                blood_type="A+",
                emergency_contact="Rami Chen 058-0165432",
            ),
            Patient(
                first_name="Itai",
                last_name="Rubin",
                id_number="201300013",
                birth_date=date(1955, 7, 4),
                phone="050-3456711",
                blood_type="O-",
                emergency_contact="Esther Rubin 050-1176543",
            ),
            Patient(
                first_name="Hadas",
                last_name="Yosef",
                id_number="201400014",
                birth_date=date(2008, 3, 20),
                phone="052-4567812",
                blood_type="A-",
                emergency_contact="Yossi Yosef 052-2187654",
            ),
            Patient(
                first_name="Ben",
                last_name="Tsur",
                id_number="201500015",
                birth_date=date(1975, 12, 1),
                phone="054-5678913",
                blood_type="B+",
                emergency_contact="Revital Tsur 054-3198765",
            ),
        ]
        session.add_all(patients)
        session.flush()

        print("  ✅ 15 patients created")

        # ── APPOINTMENTS (30 rows — the N:M bridge!) ──
        appointments = [
            # David sees cardiologist Sarah (Jan)
            Appointment(
                patient_id=1,
                doctor_id=1,
                appointment_date=date(2025, 1, 5),
                time_slot="09:00",
                diagnosis="Mild arrhythmia",
                prescription="Metoprolol 50mg",
                status="completed",
                follow_up_needed=True,
            ),
            # David follow-up with Sarah (Feb)
            Appointment(
                patient_id=1,
                doctor_id=1,
                appointment_date=date(2025, 2, 12),
                time_slot="09:30",
                diagnosis="Arrhythmia stable",
                prescription="Continue meds",
                status="completed",
                follow_up_needed=False,
            ),
            # Miriam sees neurologist Amit
            Appointment(
                patient_id=2,
                doctor_id=2,
                appointment_date=date(2025, 1, 8),
                time_slot="10:00",
                diagnosis="Migraine",
                prescription="Sumatriptan",
                status="completed",
                follow_up_needed=True,
            ),
            # Yonatan sees orthopedist Maya
            Appointment(
                patient_id=3,
                doctor_id=3,
                appointment_date=date(2025, 1, 10),
                time_slot="16:00",
                diagnosis="Knee ligament tear",
                prescription="Physical therapy",
                status="completed",
                follow_up_needed=True,
                notes="Refer to PT 3x/week",
            ),
            # Noa (child) sees pediatrician Yael
            Appointment(
                patient_id=4,
                doctor_id=4,
                appointment_date=date(2025, 1, 15),
                time_slot="08:30",
                diagnosis="Annual checkup — healthy",
                prescription=None,
                status="completed",
                follow_up_needed=False,
            ),
            # Erez emergency visit
            Appointment(
                patient_id=5,
                doctor_id=5,
                appointment_date=date(2025, 1, 18),
                time_slot="22:00",
                diagnosis="Chest pain — ruled out cardiac",
                prescription="Omeprazole",
                status="completed",
                follow_up_needed=True,
                notes="Follow up with cardiology",
            ),
            # Erez follow-up with cardiologist Noa F.
            Appointment(
                patient_id=5,
                doctor_id=6,
                appointment_date=date(2025, 1, 25),
                time_slot="17:00",
                diagnosis="Stress-related chest pain",
                prescription="Anxiety management",
                status="completed",
                follow_up_needed=False,
            ),
            # Shira sees neurologist Daniel
            Appointment(
                patient_id=6,
                doctor_id=7,
                appointment_date=date(2025, 1, 20),
                time_slot="11:00",
                diagnosis="Tension headache",
                prescription="Ibuprofen",
                status="completed",
                follow_up_needed=False,
            ),
            # Alon sees sports medicine Tamar
            Appointment(
                patient_id=7,
                doctor_id=8,
                appointment_date=date(2025, 2, 1),
                time_slot="18:00",
                diagnosis="Ankle sprain",
                prescription="RICE protocol",
                status="completed",
                follow_up_needed=True,
            ),
            # Ori (child) sees neonatal Eitan
            Appointment(
                patient_id=10,
                doctor_id=9,
                appointment_date=date(2025, 2, 5),
                time_slot="09:00",
                diagnosis="Growth check — on track",
                prescription=None,
                status="completed",
                follow_up_needed=False,
            ),
            # Roni sees cardiologist Sarah
            Appointment(
                patient_id=8,
                doctor_id=1,
                appointment_date=date(2025, 2, 10),
                time_slot="10:00",
                diagnosis="High blood pressure",
                prescription="Lisinopril 10mg",
                status="completed",
                follow_up_needed=True,
            ),
            # Gal sees orthopedist Maya
            Appointment(
                patient_id=9,
                doctor_id=3,
                appointment_date=date(2025, 2, 14),
                time_slot="15:30",
                diagnosis="Lower back pain",
                prescription="Physical therapy + stretching",
                status="completed",
                follow_up_needed=True,
            ),
            # ── Cancelled appointments ──
            Appointment(
                patient_id=6,
                doctor_id=1,
                appointment_date=date(2025, 2, 20),
                time_slot="09:00",
                status="cancelled",
            ),
            Appointment(
                patient_id=11,
                doctor_id=2,
                appointment_date=date(2025, 2, 22),
                time_slot="10:30",
                status="cancelled",
            ),
            # ── No-shows ──
            Appointment(
                patient_id=12,
                doctor_id=4,
                appointment_date=date(2025, 2, 25),
                time_slot="08:30",
                status="no_show",
            ),
            # ── Upcoming/scheduled ──
            Appointment(
                patient_id=1,
                doctor_id=1,
                appointment_date=date(2025, 3, 15),
                time_slot="09:00",
                status="scheduled",
            ),
            Appointment(
                patient_id=3,
                doctor_id=3,
                appointment_date=date(2025, 3, 18),
                time_slot="16:00",
                status="scheduled",
            ),
            Appointment(
                patient_id=5,
                doctor_id=6,
                appointment_date=date(2025, 3, 20),
                time_slot="17:30",
                status="scheduled",
            ),
            Appointment(
                patient_id=8,
                doctor_id=1,
                appointment_date=date(2025, 3, 22),
                time_slot="10:00",
                status="scheduled",
            ),
            Appointment(
                patient_id=9,
                doctor_id=3,
                appointment_date=date(2025, 3, 25),
                time_slot="15:00",
                status="scheduled",
            ),
            # ── More completed for rich query data ──
            Appointment(
                patient_id=11,
                doctor_id=5,
                appointment_date=date(2025, 1, 3),
                time_slot="23:00",
                diagnosis="Minor cut — stitched",
                prescription="Antibiotics",
                status="completed",
                follow_up_needed=False,
            ),
            Appointment(
                patient_id=12,
                doctor_id=7,
                appointment_date=date(2025, 1, 12),
                time_slot="10:30",
                diagnosis="Dizziness",
                prescription="Blood tests ordered",
                status="completed",
                follow_up_needed=True,
            ),
            Appointment(
                patient_id=13,
                doctor_id=1,
                appointment_date=date(2025, 1, 14),
                time_slot="11:00",
                diagnosis="Atrial fibrillation",
                prescription="Warfarin",
                status="completed",
                follow_up_needed=True,
                notes="Monitor INR levels weekly",
            ),
            Appointment(
                patient_id=14,
                doctor_id=4,
                appointment_date=date(2025, 1, 22),
                time_slot="09:00",
                diagnosis="Ear infection",
                prescription="Amoxicillin",
                status="completed",
                follow_up_needed=True,
            ),
            Appointment(
                patient_id=15,
                doctor_id=3,
                appointment_date=date(2025, 2, 3),
                time_slot="14:00",
                diagnosis="Herniated disc",
                prescription="PT + pain management",
                status="completed",
                follow_up_needed=True,
            ),
            Appointment(
                patient_id=2,
                doctor_id=2,
                appointment_date=date(2025, 2, 18),
                time_slot="10:00",
                diagnosis="Migraine — improved",
                prescription="Continue Sumatriptan",
                status="completed",
                follow_up_needed=False,
            ),
            Appointment(
                patient_id=7,
                doctor_id=8,
                appointment_date=date(2025, 2, 28),
                time_slot="17:00",
                diagnosis="Ankle — healing well",
                prescription="Light exercise",
                status="completed",
                follow_up_needed=False,
            ),
            Appointment(
                patient_id=4,
                doctor_id=9,
                appointment_date=date(2025, 2, 8),
                time_slot="09:30",
                diagnosis="Vaccination — routine",
                prescription=None,
                status="completed",
                follow_up_needed=False,
            ),
            Appointment(
                patient_id=13,
                doctor_id=6,
                appointment_date=date(2025, 2, 15),
                time_slot="16:30",
                diagnosis="AFib monitoring",
                prescription="Adjust Warfarin dosage",
                status="completed",
                follow_up_needed=True,
            ),
            Appointment(
                patient_id=15,
                doctor_id=8,
                appointment_date=date(2025, 3, 1),
                time_slot="18:00",
                diagnosis="Disc — PT progress review",
                prescription="Continue PT",
                status="completed",
                follow_up_needed=True,
            ),
        ]
        session.add_all(appointments)

        print("  ✅ 30 appointments created")

    print("\n🏥 DocTor database seeded successfully!")


if __name__ == "__main__":
    seed_database()
