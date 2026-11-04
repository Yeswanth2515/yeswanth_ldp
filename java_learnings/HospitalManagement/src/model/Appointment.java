package model;

import java.time.LocalDateTime;

public class Appointment {
    public enum Status {
        BOOKED,
        CANCELLED
    }

    private final String id;
    private final Patient patient;
    private final Doctor doctor;
    private final LocalDateTime dateTime;
    private Status status;

    public Appointment(String id, Patient patient, Doctor doctor,
                       LocalDateTime dateTime) {
        this.id = id;
        this.patient = patient;
        this.doctor = doctor;
        this.dateTime = dateTime;
        this.status = Status.BOOKED;
    }

    public String getId() {
        return id;
    }

    public Patient getPatient() {
        return patient;
    }

    public Doctor getDoctor() {
        return doctor;
    }

    public LocalDateTime getDateTime() {
        return dateTime;
    }

    public Status getStatus() {
        return status;
    }

    public void cancel() {
        if (status == Status.CANCELLED) {
            throw new IllegalStateException("Appointment is already cancelled.");
        }
        status = Status.CANCELLED;
    }

    @Override
    public String toString() {
        return "Appointment ID: " + id
                + " | Patient: " + patient.getName()
                + " | Doctor: " + doctor.getName()
                + " | Specialization: " + doctor.getSpecialization()
                + " | Date and time: " + dateTime
                + " | Status: " + status;
    }
}