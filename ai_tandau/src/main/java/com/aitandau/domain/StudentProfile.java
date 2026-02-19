package com.aitandau.domain;

import jakarta.persistence.*;
import lombok.Data;
import java.util.List;
import java.util.Map;

@Entity
@Data
public class StudentProfile {

    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;

    private String name;

    @ElementCollection
    private Map<String, Integer> academicGrades; // e.g., "Math": 98

    @Column(columnDefinition = "TEXT")
    private String interestsJson; // stored as JSON string

    private String preferredLanguage; // "kk" or "ru"
}
