package com.example.telugumovie.client.webclient;

import java.util.List;

import org.springframework.stereotype.Component;
import org.springframework.web.reactive.function.client.WebClient;

import com.example.telugumovie.dto.CastDto;

@Component
public class CastWebClient {

    private final WebClient webClient;

    public CastWebClient(WebClient.Builder webClientBuilder) {
        this.webClient = webClientBuilder.build();
    }

    public List<CastDto> getCastByMovieId(Long movieId) {

        return webClient
                .get()
                .uri("http://cast-service/casts/movie/{movieId}", movieId)
                .retrieve()
                .bodyToFlux(CastDto.class)
                .collectList()
                .block();
    }
}