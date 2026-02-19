package com.aitandau.dto;

import lombok.AllArgsConstructor;
import lombok.Data;
import lombok.NoArgsConstructor;

@Data
@NoArgsConstructor
@AllArgsConstructor
public class GrantResponseDTO {

    private double grantProbabilityPercent;
    private String message;
}
