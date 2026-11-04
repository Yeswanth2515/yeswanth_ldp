import model.Appointment;
import model.Doctor;
import model.Patient;
import notification.EmailNotification;
import notification.NotificationChannel;
import notification.SmsNotification;
import payment.CardPayment;
import payment.PaymentMethod;
import payment.UpiPayment;
import repository.AppointmentRepository;
import repository.MySqlAppointmentRepository;
import service.AppointmentService;

import java.math.BigDecimal;
import java.time.LocalDateTime;
import java.time.format.DateTimeFormatter;
import java.util.List;
import java.util.Map;
import java.util.Scanner;

public class Main {

    private static final Scanner scanner = new Scanner(System.in);

    private static final DateTimeFormatter FORMATTER =
            DateTimeFormatter.ofPattern("yyyy-MM-dd HH:mm");

    public static void main(String[] args) {

        AppointmentRepository repository =
                new MySqlAppointmentRepository();

        AppointmentService service = new AppointmentService(repository);

        List<Patient> patients = List.of(
                new Patient("P101", "Ravi", "9876543210",
                        "ravi@gmail.com"),
                new Patient("P102", "Anu", "9876501234",
                        "anu@gmail.com")
        );

        List<Doctor> doctors = List.of(
                new Doctor("D101", "Priya", "Cardiologist",
                        new BigDecimal("800.00")),
                new Doctor("D102", "Arun", "Dermatologist",
                        new BigDecimal("500.00"))
        );

        Map<String, Patient> patientMap = Map.of(
                "P101", patients.get(0),
                "P102", patients.get(1)
        );

        Map<String, Doctor> doctorMap = Map.of(
                "D101", doctors.get(0),
                "D102", doctors.get(1)
        );

        while (true) {
            System.out.println("\n=== Hospital Appointment System ===");
            System.out.println("1. View patients");
            System.out.println("2. View doctors");
            System.out.println("3. Book appointment");
            System.out.println("4. View appointments");
            System.out.println("5. Cancel appointment");
            System.out.println("6. Exit");
            System.out.print("Choose an option: ");

            String choice = scanner.nextLine().trim();

            try {
                switch (choice) {
                    case "1" -> patients.forEach(p ->
                            System.out.println(p.getId() + " - "
                                    + p.getName()));

                    case "2" -> doctors.forEach(d ->
                            System.out.println(d.getId() + " - Dr. "
                                    + d.getName() + " - "
                                    + d.getSpecialization()
                                    + " - Rs. " + d.getConsultationFee()));

                    case "3" -> bookAppointment(
                            service, patientMap, doctorMap);

                    case "4" -> {
                        List<Appointment> appointments =
                                service.getAllAppointments();

                        if (appointments.isEmpty()) {
                            System.out.println("No appointments found.");
                        } else {
                            appointments.forEach(System.out::println);
                        }
                    }

                    case "5" -> cancelAppointment(service);

                    case "6" -> {
                        System.out.println("Exiting application.");
                        scanner.close();
                        return;
                    }

                    default -> System.out.println("Invalid option.");
                }
            } catch (RuntimeException exception) {
                System.out.println("Error: " + exception.getMessage());
            }
        }
    }

    private static void bookAppointment(
            AppointmentService service,
            Map<String, Patient> patientMap,
            Map<String, Doctor> doctorMap) {

        System.out.print("Enter patient ID (P101/P102): ");
        String patientId = scanner.nextLine().trim();

        Patient patient = patientMap.get(patientId);

        if (patient == null) {
            throw new IllegalArgumentException("Patient not found.");
        }

        System.out.print("Enter doctor ID (D101/D102): ");
        String doctorId = scanner.nextLine().trim();

        Doctor doctor = doctorMap.get(doctorId);

        if (doctor == null) {
            throw new IllegalArgumentException("Doctor not found.");
        }

        System.out.print("Enter date and time (yyyy-MM-dd HH:mm): ");
        LocalDateTime dateTime =
                LocalDateTime.parse(scanner.nextLine().trim(), FORMATTER);

        System.out.println("Payment method: 1. UPI  2. Card");
        System.out.print("Choose payment method: ");

        PaymentMethod paymentMethod =
                switch (scanner.nextLine().trim()) {
                    case "1" -> new UpiPayment();
                    case "2" -> new CardPayment();
                    default -> throw new IllegalArgumentException(
                            "Invalid payment method.");
                };

        System.out.println("Notification: 1. Email  2. SMS");
        System.out.print("Choose notification method: ");

        NotificationChannel notificationChannel =
                switch (scanner.nextLine().trim()) {
                    case "1" -> new EmailNotification();
                    case "2" -> new SmsNotification();
                    default -> throw new IllegalArgumentException(
                            "Invalid notification method.");
                };

        Appointment appointment = service.bookAppointment(
                patient, doctor, dateTime,
                paymentMethod, notificationChannel);

        System.out.println("Appointment booked successfully!");
        System.out.println(appointment);
    }

    private static void cancelAppointment(AppointmentService service) {
        System.out.print("Enter appointment ID to cancel: ");
        String appointmentId = scanner.nextLine().trim();

        System.out.println("Notification: 1. Email  2. SMS");
        System.out.print("Choose notification method: ");

        NotificationChannel channel =
                switch (scanner.nextLine().trim()) {
                    case "1" -> new EmailNotification();
                    case "2" -> new SmsNotification();
                    default -> throw new IllegalArgumentException(
                            "Invalid notification method.");
                };

        service.cancelAppointment(appointmentId, channel);
        System.out.println("Appointment cancelled successfully.");
    }
}