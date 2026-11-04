
package repository;

import config.DatabaseConnection;
import model.Appointment;
import model.Doctor;
import model.Patient;

import java.sql.Connection;
import java.sql.PreparedStatement;
import java.sql.ResultSet;
import java.sql.SQLException;
import java.sql.Timestamp;
import java.time.LocalDateTime;
import java.util.ArrayList;
import java.util.List;
import java.util.Optional;

public class MySqlAppointmentRepository
        implements AppointmentRepository {

    private static final String SELECT_COLUMNS = """
            SELECT
                a.appointment_id,
                a.appointment_datetime,
                a.status,
                p.patient_id,
                p.name AS patient_name,
                p.phone,
                p.email,
                d.doctor_id,
                d.name AS doctor_name,
                d.specialization,
                d.consultation_fee
            FROM appointments a
            JOIN patients p ON a.patient_id = p.patient_id
            JOIN doctors d ON a.doctor_id = d.doctor_id
            """;

    @Override
    public void save(Appointment appointment) {
        String sql = """
                INSERT INTO appointments
                    (appointment_id, patient_id, doctor_id,
                     appointment_datetime, status)
                VALUES (?, ?, ?, ?, ?)
                ON DUPLICATE KEY UPDATE
                    patient_id = VALUES(patient_id),
                    doctor_id = VALUES(doctor_id),
                    appointment_datetime = VALUES(appointment_datetime),
                    status = VALUES(status)
                """;

        try (Connection connection =
                     DatabaseConnection.getConnection();
             PreparedStatement statement =
                     connection.prepareStatement(sql)) {

            statement.setString(1, appointment.getId());
            statement.setString(2, appointment.getPatient().getId());
            statement.setString(3, appointment.getDoctor().getId());
            statement.setTimestamp(
                    4, Timestamp.valueOf(appointment.getDateTime()));
            statement.setString(5, appointment.getStatus().name());

            statement.executeUpdate();

        } catch (SQLException exception) {
            throw new IllegalStateException(
                    "Could not save appointment to MySQL.",
                    exception);
        }
    }

    @Override
    public Optional<Appointment> findById(String id) {
        String sql = SELECT_COLUMNS
                + " WHERE a.appointment_id = ?";

        try (Connection connection =
                     DatabaseConnection.getConnection();
             PreparedStatement statement =
                     connection.prepareStatement(sql)) {

            statement.setString(1, id);

            try (ResultSet resultSet = statement.executeQuery()) {
                if (resultSet.next()) {
                    return Optional.of(mapAppointment(resultSet));
                }
                return Optional.empty();
            }

        } catch (SQLException exception) {
            throw new IllegalStateException(
                    "Could not find appointment in MySQL.",
                    exception);
        }
    }

    @Override
    public List<Appointment> findAll() {
        String sql = SELECT_COLUMNS
                + " ORDER BY a.appointment_datetime";

        List<Appointment> appointments = new ArrayList<>();

        try (Connection connection =
                     DatabaseConnection.getConnection();
             PreparedStatement statement =
                     connection.prepareStatement(sql);
             ResultSet resultSet = statement.executeQuery()) {

            while (resultSet.next()) {
                appointments.add(mapAppointment(resultSet));
            }

            return appointments;

        } catch (SQLException exception) {
            exception.printStackTrace();
            throw new IllegalStateException(
                    "Could not retrieve appointments from MySQL.",
                    exception);
        }
    }

    private Appointment mapAppointment(ResultSet resultSet)
            throws SQLException {

        Patient patient = new Patient(
                resultSet.getString("patient_id"),
                resultSet.getString("patient_name"),
                resultSet.getString("phone"),
                resultSet.getString("email")
        );

        Doctor doctor = new Doctor(
                resultSet.getString("doctor_id"),
                resultSet.getString("doctor_name"),
                resultSet.getString("specialization"),
                resultSet.getBigDecimal("consultation_fee")
        );

        LocalDateTime dateTime = resultSet
                .getTimestamp("appointment_datetime")
                .toLocalDateTime();

        Appointment appointment = new Appointment(
                resultSet.getString("appointment_id"),
                patient,
                doctor,
                dateTime
        );

        if ("CANCELLED".equals(
                resultSet.getString("status"))) {
            appointment.cancel();
        }

        return appointment;
    }
}
