package service;

import model.Appointment;
import model.Doctor;
import model.Patient;
import notification.NotificationChannel;
import payment.PaymentMethod;
import repository.AppointmentRepository;

import java.time.LocalDateTime;
import java.util.List;
import java.util.UUID;

public class AppointmentService {

    private final AppointmentRepository repository;

    public AppointmentService(AppointmentRepository repository) {
        this.repository = repository;
    }

    public Appointment bookAppointment(
            Patient patient,
            Doctor doctor,
            LocalDateTime dateTime,
            PaymentMethod paymentMethod,
            NotificationChannel notificationChannel) {

        if (patient == null || doctor == null
                || paymentMethod == null
                || notificationChannel == null) {
            throw new IllegalArgumentException(
                    "Patient, doctor, payment and notification are required.");
        }

        if (dateTime == null || !dateTime.isAfter(LocalDateTime.now())) {
            throw new IllegalArgumentException(
                    "Appointment must be scheduled in the future.");
        }

        boolean slotOccupied = repository.findAll().stream()
                .anyMatch(a ->
                        a.getDoctor().getId().equals(doctor.getId())
                        && a.getDateTime().equals(dateTime)
                        && a.getStatus() == Appointment.Status.BOOKED);

        if (slotOccupied) {
            throw new IllegalArgumentException(
                    "This doctor already has an appointment at that time.");
        }

        boolean paymentSuccessful =
                paymentMethod.pay(doctor.getConsultationFee());

        if (!paymentSuccessful) {
            throw new IllegalStateException(
                    "Payment failed. Appointment was not booked.");
        }

        String appointmentId =
                UUID.randomUUID().toString().substring(0, 8);

        Appointment appointment = new Appointment(
                appointmentId, patient, doctor, dateTime);

        repository.save(appointment);

        notificationChannel.send(
                patient,
                "Your appointment with Dr. " + doctor.getName()
                        + " is confirmed for " + dateTime
                        + ". Appointment ID: " + appointmentId);

        return appointment;
    }

    public void cancelAppointment(
            String appointmentId,
            NotificationChannel notificationChannel) {

        Appointment appointment = repository.findById(appointmentId)
                .orElseThrow(() -> new IllegalArgumentException(
                        "Appointment not found: " + appointmentId));

        appointment.cancel();
                repository.save(appointment);
        notificationChannel.send(
                appointment.getPatient(),
                "Your appointment " + appointmentId + " has been cancelled.");
    }

    public List<Appointment> getAllAppointments() {
        return repository.findAll();
    }
}