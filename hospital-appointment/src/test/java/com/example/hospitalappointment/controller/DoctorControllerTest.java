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

import java.util.List;

import org.junit.jupiter.api.Test;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.boot.webmvc.test.autoconfigure.AutoConfigureMockMvc;
import org.springframework.boot.webmvc.test.autoconfigure.WebMvcTest;
import org.springframework.http.MediaType;
import org.springframework.test.context.bean.override.mockito.MockitoBean;
import org.springframework.test.web.servlet.MockMvc;

import com.example.hospitalappointment.entity.Doctor;
import com.example.hospitalappointment.security.JwtService;
import com.example.hospitalappointment.service.DoctorService;
import com.fasterxml.jackson.databind.ObjectMapper;

@WebMvcTest(DoctorController.class)
@AutoConfigureMockMvc(addFilters = false)
class DoctorControllerTest {

    @Autowired
    private MockMvc mockMvc;

    private final ObjectMapper objectMapper =
            new ObjectMapper();

    @MockitoBean
    private DoctorService doctorService;

    @MockitoBean
    private JwtService jwtService;

    @Test
    void shouldGetAllDoctors() throws Exception {

        Doctor doctor = new Doctor(
                1L,
                "Dr. Rajesh",
                "Cardiologist");

        when(doctorService.getAllDoctors())
                .thenReturn(List.of(doctor));

        mockMvc.perform(get("/doctors"))
                .andExpect(status().isOk())
                .andExpect(jsonPath("$[0].id").value(1))
                .andExpect(jsonPath("$[0].name")
                        .value("Dr. Rajesh"))
                .andExpect(jsonPath("$[0].specialization")
                        .value("Cardiologist"));

        verify(doctorService)
                .getAllDoctors();
    }

    @Test
    void shouldGetDoctorById() throws Exception {

        Doctor doctor = new Doctor(
                1L,
                "Dr. Rajesh",
                "Cardiologist");

        when(doctorService.getDoctorById(1L))
                .thenReturn(doctor);

        mockMvc.perform(get("/doctors/1"))
                .andExpect(status().isOk())
                .andExpect(jsonPath("$.id").value(1))
                .andExpect(jsonPath("$.name")
                        .value("Dr. Rajesh"))
                .andExpect(jsonPath("$.specialization")
                        .value("Cardiologist"));

        verify(doctorService)
                .getDoctorById(1L);
    }

    @Test
    void shouldAddDoctor() throws Exception {

        Doctor doctor = new Doctor(
                1L,
                "Dr. Priya",
                "Dermatologist");

        when(doctorService.addDoctor(any(Doctor.class)))
                .thenReturn(doctor);

        mockMvc.perform(
                post("/doctors")
                        .contentType(MediaType.APPLICATION_JSON)
                        .content(
                                objectMapper
                                        .writeValueAsString(doctor)))
                .andExpect(status().isOk())
                .andExpect(jsonPath("$.id").value(1))
                .andExpect(jsonPath("$.name")
                        .value("Dr. Priya"))
                .andExpect(jsonPath("$.specialization")
                        .value("Dermatologist"));

        verify(doctorService)
                .addDoctor(any(Doctor.class));
    }

    @Test
    void shouldUpdateDoctor() throws Exception {

        Doctor updatedDoctor = new Doctor(
                1L,
                "Dr. Rajesh Kumar",
                "Neurologist");

        when(doctorService.updateDoctor(
                eq(1L),
                any(Doctor.class)))
                .thenReturn(updatedDoctor);

        mockMvc.perform(
                put("/doctors/1")
                        .contentType(MediaType.APPLICATION_JSON)
                        .content(
                                objectMapper
                                        .writeValueAsString(
                                                updatedDoctor)))
                .andExpect(status().isOk())
                .andExpect(jsonPath("$.id").value(1))
                .andExpect(jsonPath("$.name")
                        .value("Dr. Rajesh Kumar"))
                .andExpect(jsonPath("$.specialization")
                        .value("Neurologist"));

        verify(doctorService)
                .updateDoctor(
                        eq(1L),
                        any(Doctor.class));
    }

    @Test
    void shouldDeleteDoctor() throws Exception {

        doNothing()
                .when(doctorService)
                .deleteDoctor(1L);

        mockMvc.perform(delete("/doctors/1"))
                .andExpect(status().isOk());

        verify(doctorService)
                .deleteDoctor(1L);
    }
}