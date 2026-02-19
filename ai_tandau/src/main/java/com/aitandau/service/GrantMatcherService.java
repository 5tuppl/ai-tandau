package com.aitandau.service;

import com.aitandau.dto.GrantResponseDTO;
import org.springframework.stereotype.Service;

@Service
public class GrantMatcherService {

    private static final int UNT_THRESHOLD = 115;
    private static final double RURAL_QUOTA_BONUS = 30.0;

    /**
     * Calculates grant probability based on UNT score and rural status.
     *
     * Base probability: scaled from 0–100% relative to UNT score vs threshold.
     * Rural quota: adds a 30% bonus for rural applicants (capped at 100%).
     *
     * @param untScore   student's UNT exam score
     * @param isRural    whether the student is from a rural area
     * @return GrantResponseDTO with probability percentage and descriptive message
     */
    public GrantResponseDTO calculateGrantProbability(int untScore, boolean isRural) {
        double probability;

        if (untScore >= UNT_THRESHOLD) {
            // Scores at or above the threshold start at 60% and scale up to 100%
            // Each point above threshold adds roughly 2% (capped at 100%)
            probability = 60.0 + Math.min(40.0, (untScore - UNT_THRESHOLD) * 2.0);
        } else {
            // Scores below threshold scale linearly from 0% to 60%
            probability = (untScore / (double) UNT_THRESHOLD) * 60.0;
        }

        if (isRural) {
            probability = Math.min(100.0, probability + RURAL_QUOTA_BONUS);
        }

        String message = buildMessage(untScore, isRural, probability);
        return new GrantResponseDTO(Math.round(probability * 10.0) / 10.0, message);
    }

    private String buildMessage(int untScore, boolean isRural, double probability) {
        StringBuilder sb = new StringBuilder();
        if (untScore >= UNT_THRESHOLD) {
            sb.append("UNT score ").append(untScore)
              .append(" meets the threshold of ").append(UNT_THRESHOLD).append(". ");
        } else {
            sb.append("UNT score ").append(untScore)
              .append(" is below the threshold of ").append(UNT_THRESHOLD).append(". ");
        }
        if (isRural) {
            sb.append("Rural quota bonus of ").append((int) RURAL_QUOTA_BONUS)
              .append("% applied. ");
        }
        sb.append("Estimated grant probability: ").append(probability).append("%.");
        return sb.toString();
    }
}
