package com.example.telugumovie.dto;

import java.util.List;

import com.example.telugumovie.entity.Movie;

import lombok.AllArgsConstructor;
import lombok.Getter;
import lombok.NoArgsConstructor;
import lombok.Setter;

@Getter
@Setter
@NoArgsConstructor
@AllArgsConstructor
public class MovieDetailsDto {

    private Movie movie;

    private List<CastDto> cast;
}