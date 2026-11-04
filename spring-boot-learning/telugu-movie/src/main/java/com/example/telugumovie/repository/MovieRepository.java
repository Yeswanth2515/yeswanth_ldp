package com.example.telugumovie.repository;

import org.springframework.data.jpa.repository.JpaRepository;

import com.example.telugumovie.entity.Movie;

public interface MovieRepository extends JpaRepository<Movie, Long> {

}