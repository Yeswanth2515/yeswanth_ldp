package com.example.telugumovie.service;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertThrows;
import static org.mockito.Mockito.never;
import static org.mockito.Mockito.verify;
import static org.mockito.Mockito.when;

import java.util.List;
import java.util.Optional;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.api.extension.ExtendWith;

import org.mockito.InjectMocks;
import org.mockito.Mock;
import org.mockito.junit.jupiter.MockitoExtension;

import com.example.telugumovie.entity.Movie;
import com.example.telugumovie.repository.MovieRepository;

@ExtendWith(MockitoExtension.class)
class MovieServiceTest {

    @Mock
    private MovieRepository movieRepository;

    @InjectMocks
    private MovieService movieService;

    @Test
    void shouldGetAllMovies() {

        Movie movie1 = new Movie(
                1L,
                "Baahubali",
                "S. S. Rajamouli",
                9.0
        );

        Movie movie2 = new Movie(
                2L,
                "RRR",
                "S. S. Rajamouli",
                8.0
        );

        when(movieRepository.findAll())
                .thenReturn(List.of(movie1, movie2));

        List<Movie> movies = movieService.getAllMovies();

        assertEquals(2, movies.size());
        assertEquals("Baahubali", movies.get(0).getName());
        assertEquals("RRR", movies.get(1).getName());

        verify(movieRepository).findAll();
    }

    @Test
    void shouldGetMovieById() {

        Movie movie = new Movie(
                1L,
                "Baahubali",
                "S. S. Rajamouli",
                9.0
        );

        when(movieRepository.findById(1L))
                .thenReturn(Optional.of(movie));

        Movie result = movieService.getMovieById(1L);

        assertEquals(1L, result.getId());
        assertEquals("Baahubali", result.getName());
        assertEquals("S. S. Rajamouli", result.getDirector());
        assertEquals(9.0, result.getRating());

        verify(movieRepository).findById(1L);
    }

    @Test
    void shouldThrowExceptionWhenMovieNotFound() {

        when(movieRepository.findById(10L))
                .thenReturn(Optional.empty());

        RuntimeException exception = assertThrows(
                RuntimeException.class,
                () -> movieService.getMovieById(10L)
        );

        assertEquals("Movie not found", exception.getMessage());

        verify(movieRepository).findById(10L);
    }

    @Test
    void shouldAddMovie() {

        Movie movie = new Movie(
                null,
                "Jersey",
                "Gowtam Tinnanuri",
                8.5
        );

        Movie savedMovie = new Movie(
                6L,
                "Jersey",
                "Gowtam Tinnanuri",
                8.5
        );

        when(movieRepository.save(movie))
                .thenReturn(savedMovie);

        Movie result = movieService.addMovie(movie);

        assertEquals(6L, result.getId());
        assertEquals("Jersey", result.getName());
        assertEquals("Gowtam Tinnanuri", result.getDirector());
        assertEquals(8.5, result.getRating());

        verify(movieRepository).save(movie);
    }

    @Test
    void shouldUpdateMovie() {

        Movie existingMovie = new Movie(
                1L,
                "Baahubali",
                "S. S. Rajamouli",
                9.0
        );

        Movie updatedMovie = new Movie(
                1L,
                "Baahubali 2",
                "S. S. Rajamouli",
                9.5
        );

        when(movieRepository.findById(1L))
                .thenReturn(Optional.of(existingMovie));

        when(movieRepository.save(existingMovie))
                .thenReturn(updatedMovie);

        Movie result = movieService.updateMovie(1L, updatedMovie);

        assertEquals(1L, result.getId());
        assertEquals("Baahubali 2", result.getName());
        assertEquals("S. S. Rajamouli", result.getDirector());
        assertEquals(9.5, result.getRating());

        verify(movieRepository).findById(1L);
        verify(movieRepository).save(existingMovie);
    }

    @Test
    void shouldDeleteMovie() {

        when(movieRepository.existsById(1L))
                .thenReturn(true);

        movieService.deleteMovie(1L);

        verify(movieRepository).existsById(1L);
        verify(movieRepository).deleteById(1L);
    }

    @Test
    void shouldThrowExceptionWhenDeletingNonExistingMovie() {

        when(movieRepository.existsById(10L))
                .thenReturn(false);

        RuntimeException exception = assertThrows(
                RuntimeException.class,
                () -> movieService.deleteMovie(10L)
        );

        assertEquals("Movie not found", exception.getMessage());

        verify(movieRepository).existsById(10L);
        verify(movieRepository, never()).deleteById(10L);
    }
}