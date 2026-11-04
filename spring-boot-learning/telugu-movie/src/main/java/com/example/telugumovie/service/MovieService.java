package com.example.telugumovie.service;

import java.util.Arrays;
import java.util.List;

import org.springframework.stereotype.Service;

import com.example.telugumovie.dto.CastDto;
import com.example.telugumovie.dto.MovieDetailsDto;
import com.example.telugumovie.entity.Movie;
import com.example.telugumovie.repository.MovieRepository;
import org.springframework.web.client.RestClient;
import org.springframework.beans.factory.annotation.Qualifier;

import com.example.telugumovie.client.feign.CastFeignClient;
import com.example.telugumovie.client.webclient.CastWebClient;

@Service
public class MovieService {

    private final MovieRepository movieRepository;
    private final RestClient.Builder restClientBuilder;
    private final CastFeignClient castFeignClient;
    private final CastWebClient castWebClient;
    public MovieService(MovieRepository movieRepository, @Qualifier("loadBalancedRestClientBuilder")RestClient.Builder restClientBuilder, CastFeignClient castFeignClient, CastWebClient castWebClient) {
        this.movieRepository = movieRepository;
        this.restClientBuilder = restClientBuilder;
        this.castFeignClient = castFeignClient;
        this.castWebClient = castWebClient;
    }

    public List<Movie> getAllMovies() {
        return movieRepository.findAll();
    }

    public Movie getMovieById(Long id) {
        return movieRepository.findById(id)
                .orElseThrow(() -> new RuntimeException("Movie not found"));
    }

    public Movie addMovie(Movie movie) {
        return movieRepository.save(movie);
    }

    public Movie updateMovie(Long id, Movie movie) {

        Movie existingMovie = movieRepository.findById(id)
                .orElseThrow(() -> new RuntimeException("Movie not found"));

        existingMovie.setName(movie.getName());
        existingMovie.setDirector(movie.getDirector());
        existingMovie.setRating(movie.getRating());

        return movieRepository.save(existingMovie);
    }

    public void deleteMovie(Long id) {

        if (!movieRepository.existsById(id)) {
            throw new RuntimeException("Movie not found");
        }

        movieRepository.deleteById(id);
    }
    public MovieDetailsDto getMovieDetails(Long id) {

        Movie movie = getMovieById(id);

        CastDto[] cast = restClientBuilder
                .build()
                .get()
                .uri("http://cast-service/casts/movie/{movieId}", id)
                .retrieve()
                .body(CastDto[].class);

        return new MovieDetailsDto(
                movie,
                cast == null ? List.of() : Arrays.asList(cast)
        );
    }
    public MovieDetailsDto getMovieDetailsUsingWebClient(Long id) {

        Movie movie = getMovieById(id);

        List<CastDto> cast =
                castWebClient.getCastByMovieId(id);

        return new MovieDetailsDto(
                movie,
                cast
        );
    }
    public MovieDetailsDto getMovieDetailsUsingFeign(Long id) {

        Movie movie = getMovieById(id);

        List<CastDto> cast =
            castFeignClient.getCastByMovieId(id);

        return new MovieDetailsDto(
                movie,
                cast
        );
    }
    
}