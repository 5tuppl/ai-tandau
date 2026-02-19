package com.aitandau.controller;

import com.aitandau.dto.GrantResponseDTO;
import com.aitandau.service.GrantMatcherService;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;

@RestController
@RequestMapping("/api/v1")
public class TandauController {

    private final GrantMatcherService grantMatcherService;

    public TandauController(GrantMatcherService grantMatcherService) {
        this.grantMatcherService = grantMatcherService;
    }

    /**
     * POST /api/v1/grant-check
     *
     * Request body (JSON):
     * {
     *   "untScore": 120,
     *   "rural": true
     * }
     */
    @PostMapping("/grant-check")
    public ResponseEntity<GrantResponseDTO> checkGrant(@RequestBody GrantCheckRequest request) {
        GrantResponseDTO response = grantMatcherService.calculateGrantProbability(
                request.getUntScore(), request.isRural());
        return ResponseEntity.ok(response);
    }

    // Inner request DTO (kept local since it's only used by this endpoint)
    public static class GrantCheckRequest {
        private int untScore;
        private boolean rural;

        public int getUntScore() { return untScore; }
        public void setUntScore(int untScore) { this.untScore = untScore; }

        public boolean isRural() { return rural; }
        public void setRural(boolean rural) { this.rural = rural; }
    }
}
