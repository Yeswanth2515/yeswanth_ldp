package com.example.cast_service.service;

import java.util.List;

import org.springframework.stereotype.Service;

import com.example.cast_service.entity.Cast;
import com.example.cast_service.repository.CastRepository;

@Service
public class CastService {

    private final CastRepository castRepository;

    public CastService(CastRepository castRepository) {
        this.castRepository = castRepository;
    }

    public List<Cast> getAllCast() {
        return castRepository.findAll();
    }

    public Cast getCastById(Long id) {
        return castRepository.findById(id)
                .orElseThrow(() -> new RuntimeException("Cast not found"));
    }

    public List<Cast> getCastByMovieId(Long movieId) {
        return castRepository.findByMovieId(movieId);
    }

    public Cast addCast(Cast cast) {
        return castRepository.save(cast);
    }

    public void deleteCast(Long id) {
        if (!castRepository.existsById(id)) {
            throw new RuntimeException("Cast not found");
        }

        castRepository.deleteById(id);
    }
}