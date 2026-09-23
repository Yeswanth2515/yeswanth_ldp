package com.example.hospitalappointment.exception;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertNotNull;


import org.junit.jupiter.api.Test;
import org.springframework.http.ResponseEntity;

class GlobalExceptionHandlerTest {

    private final GlobalExceptionHandler handler =
            new GlobalExceptionHandler();

    @Test
    void shouldHandleResourceNotFoundException() {

        ResourceNotFoundException exception =
                new ResourceNotFoundException(
                        "Doctor not found with id: 999");

        ResponseEntity<ErrorResponse> response =
                handler.handleResourceNotFound(exception);

        assertNotNull(response);

        assertEquals(404, response.getStatusCode().value());

        ErrorResponse errorResponse =
                response.getBody();

        assertNotNull(errorResponse);

        assertEquals(404, errorResponse.getStatus());

        assertEquals(
                "Not Found",
                errorResponse.getError());

        assertEquals(
                "Doctor not found with id: 999",
                errorResponse.getMessage());

        assertNotNull(
                errorResponse.getTimestamp());
    }
}