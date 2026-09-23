package com.example.hospitalappointment.controller;

import static org.mockito.ArgumentMatchers.any;
import static org.mockito.ArgumentMatchers.eq;
import static org.mockito.Mockito.doNothing;
import static org.mockito.Mockito.verify;
import static org.mockito.Mockito.when;
import static org.springframework.test.web.servlet.request.MockMvcRequestBuilders.delete;
import static org.springframework.test.web.servlet.request.MockMvcRequestBuilders.get;
import static org.springframework.test.web.servlet.request.MockMvcRequestBuilders.post;
import static org.springframework.test.web.servlet.request.MockMvcRequestBuilders.put;
import static org.springframework.test.web.servlet.result.MockMvcResultMatchers.jsonPath;
import static org.springframework.test.web.servlet.result.MockMvcResultMatchers.status;

import java.time.LocalDate;
import java.util.List;

import org.junit.jupiter.api.Test;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.boot.webmvc.test.autoconfigure.AutoConfigureMockMvc;
import org.springframework.boot.webmvc.test.autoconfigure.WebMvcTest;
import org.springframework.http.MediaType;
import org.springframework.test.context.bean.override.mockito.MockitoBean;
import org.springframework.test.web.servlet.MockMvc;

import com.example.hospitalappointment.entity.Appointment;
import com.example.hospitalappointment.security.JwtService;
import com.example.hospitalappointment.service.AppointmentService;

@WebMvcTest(AppointmentController.class)
@AutoConfigureMockMvc(addFilters = false)
class AppointmentControllerTest {

    @Autowired
    private MockMvc mockMvc;

    @MockitoBean
    private AppointmentService appointmentService;

    @MockitoBean
    private JwtService jwtService;

    @Test
    void shouldGetAllAppointments() throws Exception {

        Appointment appointment = new Appointment(
                1L,
                "Yeswanth",
                1L,
                LocalDate.of(2026, 9, 25),
                "BOOKED");

        when(appointmentService.getAllAppointments())
                .thenReturn(List.of(appointment));

        mockMvc.perform(get("/appointments"))
                .andExpect(status().isOk())
                .andExpect(jsonPath("$[0].id").value(1))
                .andExpect(jsonPath("$[0].patientName")
                        .value("Yeswanth"))
                .andExpect(jsonPath("$[0].doctorId")
                        .value(1))
                .andExpect(jsonPath("$[0].appointmentDate")
                        .value("2026-09-25"))
                .andExpect(jsonPath("$[0].status")
                        .value("BOOKED"));

        verify(appointmentService)
                .getAllAppointments();
    }

    @Test
    void shouldGetAppointmentById() throws Exception {

        Appointment appointment = new Appointment(
                1L,
                "Yeswanth",
                1L,
                LocalDate.of(2026, 9, 25),
                "BOOKED");

        when(appointmentService.getAppointmentById(1L))
                .thenReturn(appointment);

        mockMvc.perform(get("/appointments/1"))
                .andExpect(status().isOk())
                .andExpect(jsonPath("$.id").value(1))
                .andExpect(jsonPath("$.patientName")
                        .value("Yeswanth"))
                .andExpect(jsonPath("$.doctorId")
                        .value(1))
                .andExpect(jsonPath("$.appointmentDate")
                        .value("2026-09-25"))
                .andExpect(jsonPath("$.status")
                        .value("BOOKED"));

        verify(appointmentService)
                .getAppointmentById(1L);
    }

    @Test
    void shouldBookAppointment() throws Exception {

        Appointment appointment = new Appointment(
                1L,
                "Rahul",
                1L,
                LocalDate.of(2026, 9, 26),
                "BOOKED");

        when(appointmentService.bookAppointment(
                any(Appointment.class)))
                .thenReturn(appointment);

        String requestBody = """
                {
                    "patientName": "Rahul",
                    "doctorId": 1,
                    "appointmentDate": "2026-09-26",
                    "status": "BOOKED"
                }
                """;

        mockMvc.perform(
                post("/appointments")
                        .contentType(MediaType.APPLICATION_JSON)
                        .content(requestBody))
                .andExpect(status().isOk())
                .andExpect(jsonPath("$.id").value(1))
                .andExpect(jsonPath("$.patientName")
                        .value("Rahul"))
                .andExpect(jsonPath("$.doctorId")
                        .value(1))
                .andExpect(jsonPath("$.appointmentDate")
                        .value("2026-09-26"))
                .andExpect(jsonPath("$.status")
                        .value("BOOKED"));

        verify(appointmentService)
                .bookAppointment(
                        any(Appointment.class));
    }

    @Test
void shouldUpdateAppointmentStatus() throws Exception {

    Appointment appointment = new Appointment(
            1L,
            "Yeswanth",
            1L,
            LocalDate.of(2026, 9, 25),
            "CONFIRMED");

    when(appointmentService.updateStatus(
            eq(1L),
            any(String.class)))
            .thenReturn(appointment);

    mockMvc.perform(
            put("/appointments/1/status")
                    .contentType(MediaType.APPLICATION_JSON)
                    .content("\"CONFIRMED\""))
            .andExpect(status().isOk())
            .andExpect(jsonPath("$.id").value(1))
            .andExpect(jsonPath("$.patientName")
                    .value("Yeswanth"))
            .andExpect(jsonPath("$.doctorId")
                    .value(1))
            .andExpect(jsonPath("$.appointmentDate")
                    .value("2026-09-25"))
            .andExpect(jsonPath("$.status")
                    .value("CONFIRMED"));

    verify(appointmentService)
            .updateStatus(
                    eq(1L),
                    any(String.class));
}

    @Test
    void shouldDeleteAppointment() throws Exception {

        doNothing()
                .when(appointmentService)
                .deleteAppointment(1L);

        mockMvc.perform(delete("/appointments/1"))
                .andExpect(status().isOk());

        verify(appointmentService)
                .deleteAppointment(1L);
    }

    @Test
    void shouldGetAppointmentsByDoctorId() throws Exception {

        Appointment appointment = new Appointment(
                1L,
                "Yeswanth",
                1L,
                LocalDate.of(2026, 9, 25),
                "BOOKED");

        when(appointmentService
                .getAppointmentsByDoctorId(1L))
                .thenReturn(List.of(appointment));

        mockMvc.perform(
                get("/appointments/doctor/1"))
                .andExpect(status().isOk())
                .andExpect(jsonPath("$[0].id")
                        .value(1))
                .andExpect(jsonPath("$[0].patientName")
                        .value("Yeswanth"))
                .andExpect(jsonPath("$[0].doctorId")
                        .value(1))
                .andExpect(jsonPath("$[0].status")
                        .value("BOOKED"));

        verify(appointmentService)
                .getAppointmentsByDoctorId(1L);
    }
}