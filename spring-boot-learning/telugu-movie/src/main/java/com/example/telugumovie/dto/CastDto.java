package com.example.telugumovie.dto;

import lombok.AllArgsConstructor;
import lombok.Getter;
import lombok.NoArgsConstructor;
import lombok.Setter;

@Getter
@Setter
@NoArgsConstructor
@AllArgsConstructor
public class CastDto {

    private Long id;

    private Long movieId;

    private String actorName;

    private String role;
}