package com.example.telugumovie.controller;

import java.util.List;

import org.springframework.hateoas.CollectionModel;
import org.springframework.hateoas.EntityModel;

import static org.springframework.hateoas.server.mvc.WebMvcLinkBuilder.linkTo;
import static org.springframework.hateoas.server.mvc.WebMvcLinkBuilder.methodOn;

import org.springframework.web.bind.annotation.DeleteMapping;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PathVariable;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.PutMapping;
import org.springframework.web.bind.annotation.RequestBody;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;
import com.example.telugumovie.dto.MovieDetailsDto;
import com.example.telugumovie.entity.Movie;
import com.example.telugumovie.service.MovieService;

@RestController
@RequestMapping("/movies")
public class MovieController {

    private final MovieService movieService;

    public MovieController(MovieService movieService) {
        this.movieService = movieService;
    }

    @GetMapping
    public CollectionModel<EntityModel<Movie>> getAllMovies() {

        List<EntityModel<Movie>> movies = movieService.getAllMovies()
                .stream()
                .map(movie -> EntityModel.of(
                        movie,
                        linkTo(methodOn(MovieController.class)
                                .getMovieById(movie.getId()))
                                .withSelfRel()
                ))
                .toList();

        return CollectionModel.of(
                movies,
                linkTo(methodOn(MovieController.class)
                        .getAllMovies())
                        .withSelfRel()
        );
    }

    @GetMapping("/{id}")
    public EntityModel<Movie> getMovieById(@PathVariable Long id) {

        Movie movie = movieService.getMovieById(id);

        return EntityModel.of(
                movie,
                linkTo(methodOn(MovieController.class)
                        .getMovieById(id))
                        .withSelfRel(),

                linkTo(methodOn(MovieController.class)
                        .getAllMovies())
                        .withRel("all-movies")
        );
    }

    @PostMapping
    public EntityModel<Movie> addMovie(@RequestBody Movie movie) {

        Movie savedMovie = movieService.addMovie(movie);

        return EntityModel.of(
                savedMovie,
                linkTo(methodOn(MovieController.class)
                        .getMovieById(savedMovie.getId()))
                        .withSelfRel(),

                linkTo(methodOn(MovieController.class)
                        .getAllMovies())
                        .withRel("all-movies")
        );
    }

    @PutMapping("/{id}")
    public EntityModel<Movie> updateMovie(
            @PathVariable Long id,
            @RequestBody Movie movie) {

        Movie updatedMovie = movieService.updateMovie(id, movie);

        return EntityModel.of(
                updatedMovie,
                linkTo(methodOn(MovieController.class)
                        .getMovieById(id))
                        .withSelfRel(),

                linkTo(methodOn(MovieController.class)
                        .getAllMovies())
                        .withRel("all-movies")
        );
    }

    @DeleteMapping("/{id}")
    public CollectionModel<EntityModel<Void>> deleteMovie(
            @PathVariable Long id) {

        movieService.deleteMovie(id);

        return CollectionModel.of(
                List.of(),
                linkTo(methodOn(MovieController.class)
                        .getAllMovies())
                        .withRel("all-movies")
        );
    }
    @GetMapping("/{id}/details")
        public MovieDetailsDto getMovieDetails(
                @PathVariable Long id) {

                return movieService.getMovieDetails(id);
        }

        @GetMapping("/{id}/details-webclient")
        public MovieDetailsDto getMovieDetailsUsingWebClient(
                @PathVariable Long id) {

                return movieService.getMovieDetailsUsingWebClient(id);
        }
        @GetMapping("/{id}/details-feign")
        public MovieDetailsDto getMovieDetailsUsingFeign(
                @PathVariable Long id) {

        return movieService.getMovieDetailsUsingFeign(id);
        }
}