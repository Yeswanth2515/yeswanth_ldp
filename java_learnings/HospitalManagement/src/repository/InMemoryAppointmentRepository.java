
package repository;

import model.Appointment;

import java.util.ArrayList;
import java.util.List;
import java.util.Optional;

public class InMemoryAppointmentRepository
        implements AppointmentRepository {

    private final List<Appointment> appointments = new ArrayList<>();

    @Override
    public void save(Appointment appointment) {
        appointments.removeIf(
                existing -> existing.getId().equals(appointment.getId()));

        appointments.add(appointment);
    }

    @Override
    public Optional<Appointment> findById(String id) {
        return appointments.stream()
                .filter(appointment -> appointment.getId().equals(id))
                .findFirst();
    }

    @Override
    public List<Appointment> findAll() {
        return new ArrayList<>(appointments);
    }
}
