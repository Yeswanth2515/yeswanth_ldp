package com.example.telugumovie.client.feign;

import java.util.List;

import org.springframework.cloud.openfeign.FeignClient;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PathVariable;

import com.example.telugumovie.dto.CastDto;

@FeignClient(name = "cast-service")
public interface CastFeignClient {

    @GetMapping("/casts/movie/{movieId}")
    List<CastDto> getCastByMovieId(
            @PathVariable Long movieId
    );
}