package com.snapsell.snapsell.controller;

import com.snapsell.snapsell.entity.Listing;
import com.snapsell.snapsell.repository.ListingRepository;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.web.bind.annotation.*;

import java.math.BigDecimal;
import java.math.RoundingMode;
import java.util.HashMap;
import java.util.List;
import java.util.Map;

@RestController
@RequestMapping("/api")
public class PriceSuggestionController {

    @Autowired
    private ListingRepository listingRepository;

    @GetMapping("/price-suggestion")
    public Map<String, Object> priceSuggestion(@RequestParam Long categoryId) {
        Map<String, Object> response = new HashMap<>();

        // Get all listings in this category (including sold — they show real prices)
        List<Listing> listings = listingRepository.findByCategoryIdAndStatus(
                categoryId, Listing.Status.AVAILABLE);

        // Also consider sold items (they represent real transaction prices)
        List<Listing> soldListings = listingRepository.findByStatus(Listing.Status.SOLD);
        // Filter to just this category
        for (Listing l : soldListings) {
            if (l.getCategory() != null && l.getCategory().getId().equals(categoryId)) {
                listings.add(l);
            }
        }

        if (listings.isEmpty()) {
            response.put("available", false);
            response.put("message", "No similar items yet — be the first to set a price!");
            return response;
        }

        // Calculate min, max, avg
        BigDecimal min = null;
        BigDecimal max = null;
        BigDecimal sum = BigDecimal.ZERO;
        int count = 0;

        for (Listing l : listings) {
            if (l.getPrice() == null) continue;
            BigDecimal p = l.getPrice();

            if (min == null || p.compareTo(min) < 0) min = p;
            if (max == null || p.compareTo(max) > 0) max = p;
            sum = sum.add(p);
            count++;
        }

        if (count == 0) {
            response.put("available", false);
            response.put("message", "No price data available yet.");
            return response;
        }

        BigDecimal avg = sum.divide(BigDecimal.valueOf(count), 2, RoundingMode.HALF_UP);

        response.put("available", true);
        response.put("min", min);
        response.put("max", max);
        response.put("avg", avg);
        response.put("count", count);
        response.put("message", String.format(
                "Similar items range from ₹%s to ₹%s · Average: ₹%s · Based on %d listings",
                min.toPlainString(), max.toPlainString(), avg.toPlainString(), count));

        return response;
    }
}