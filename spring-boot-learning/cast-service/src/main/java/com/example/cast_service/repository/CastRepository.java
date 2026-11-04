package com.example.cast_service.repository;

import java.util.List;

import org.springframework.data.jpa.repository.JpaRepository;

import com.example.cast_service.entity.Cast;

public interface CastRepository extends JpaRepository<Cast, Long> {

    List<Cast> findByMovieId(Long movieId);
}