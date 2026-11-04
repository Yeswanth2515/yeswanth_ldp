package com.example.cast_service.controller;

import java.util.List;

import org.springframework.web.bind.annotation.DeleteMapping;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PathVariable;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.RequestBody;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;

import com.example.cast_service.entity.Cast;
import com.example.cast_service.service.CastService;

@RestController
@RequestMapping("/casts")
public class CastController {

    private final CastService castService;

    public CastController(CastService castService) {
        this.castService = castService;
    }

    @GetMapping
    public List<Cast> getAllCast() {
        return castService.getAllCast();
    }

    @GetMapping("/{id}")
    public Cast getCastById(@PathVariable Long id) {
        return castService.getCastById(id);
    }

    @GetMapping("/movie/{movieId}")
    public List<Cast> getCastByMovieId(
            @PathVariable Long movieId) {

        return castService.getCastByMovieId(movieId);
    }

    @PostMapping
    public Cast addCast(@RequestBody Cast cast) {
        return castService.addCast(cast);
    }

    @DeleteMapping("/{id}")
    public void deleteCast(@PathVariable Long id) {
        castService.deleteCast(id);
    }
}