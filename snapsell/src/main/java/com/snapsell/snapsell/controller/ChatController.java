package com.snapsell.snapsell.controller;

import com.snapsell.snapsell.entity.Conversation;
import com.snapsell.snapsell.entity.Listing;
import com.snapsell.snapsell.entity.Message;
import com.snapsell.snapsell.entity.User;
import com.snapsell.snapsell.repository.UserRepository;
import com.snapsell.snapsell.service.ChatService;
import com.snapsell.snapsell.service.ListingService;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.security.core.Authentication;
import org.springframework.stereotype.Controller;
import org.springframework.ui.Model;
import org.springframework.web.bind.annotation.*;
import org.springframework.web.servlet.mvc.support.RedirectAttributes;

import java.util.List;

@Controller
@RequestMapping("/chat")
public class ChatController {

    @Autowired
    private ChatService chatService;

    @Autowired
    private ListingService listingService;

    @Autowired
    private UserRepository userRepository;

    @GetMapping
    public String inbox(Authentication auth, Model model) {
        User me = userRepository.findByEmail(auth.getName()).orElseThrow();
        List<Conversation> conversations = chatService.getUserConversations(me);
        model.addAttribute("conversations", conversations);
        model.addAttribute("currentUser", me);
        return "chat/inbox";
    }

    @GetMapping("/start/{listingId}")
    public String startChat(@PathVariable Long listingId,
                            Authentication auth,
                            RedirectAttributes ra) {
        User me = userRepository.findByEmail(auth.getName()).orElseThrow();
        Listing listing = listingService.getById(listingId);

        if (listing == null) {
            ra.addFlashAttribute("error", "Listing not found.");
            return "redirect:/listings";
        }

        if (listing.getSeller().getId().equals(me.getId())) {
            ra.addFlashAttribute("error", "You can't chat with yourself!");
            return "redirect:/listings/" + listingId;
        }

        Conversation conv = chatService.startOrGetConversation(listing, me);
        return "redirect:/chat/" + conv.getId();
    }

    @GetMapping("/{id}")
    public String conversation(@PathVariable Long id,
                               Authentication auth,
                               Model model) {
        User me = userRepository.findByEmail(auth.getName()).orElseThrow();
        Conversation conv = chatService.getById(id);

        if (conv == null) return "redirect:/chat";

        // Security: only buyer or seller can view
        if (!conv.getBuyer().getId().equals(me.getId())
                && !conv.getSeller().getId().equals(me.getId())) {
            return "redirect:/chat";
        }

        chatService.markMessagesAsRead(id);

        model.addAttribute("conversation", conv);
        model.addAttribute("messages", chatService.getMessages(id));
        model.addAttribute("currentUser", me);
        return "chat/conversation";
    }

    @PostMapping("/{id}/send")
    public String sendMessage(@PathVariable Long id,
                              @RequestParam("content") String content,
                              Authentication auth) {
        User me = userRepository.findByEmail(auth.getName()).orElseThrow();
        Conversation conv = chatService.getById(id);

        if (conv == null) return "redirect:/chat";
        if (!conv.getBuyer().getId().equals(me.getId())
                && !conv.getSeller().getId().equals(me.getId())) {
            return "redirect:/chat";
        }

        if (content != null && !content.trim().isEmpty()) {
            chatService.sendMessage(conv, me, content.trim());
        }
        return "redirect:/chat/" + id;
    }
}