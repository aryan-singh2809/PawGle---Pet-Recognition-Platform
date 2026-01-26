"use client";
import React, { useState, useEffect } from "react";
import { motion, AnimatePresence } from "framer-motion";

const BACKEND_URL = process.env.NEXT_PUBLIC_BACKEND_API_PORT;

const BackendPreloader = ({ children }) => {
  const [isBackendReady, setIsBackendReady] = useState(false);
  const [loadingMessage, setLoadingMessage] = useState("Connecting to server...");
  const [retryCount, setRetryCount] = useState(0);

  useEffect(() => {
    const wakeUpBackend = async () => {
      const messages = [
        "Connecting to server...",
        "Waking up the server...",
        "Almost there...",
        "Just a moment...",
        "Server is starting up...",
      ];

      let attempts = 0;
      const maxAttempts = 12; // 12 attempts * 5 seconds = 60 seconds max wait
      const retryDelay = 5000; // 5 seconds between retries

      const tryConnect = async () => {
        try {
          // Use the dedicated health check endpoint
          const response = await fetch(`${BACKEND_URL}/api/auth/health/`, {
            method: "GET",
            signal: AbortSignal.timeout(10000), // 10 second timeout
          });

          if (response.ok) {
            setIsBackendReady(true);
            return true;
          }
        } catch (error) {
          console.log(`Backend connection attempt ${attempts + 1} failed:`, error.message);
        }
        return false;
      };

      // First attempt
      const initialSuccess = await tryConnect();
      if (initialSuccess) return;

      // Retry loop with cycling messages
      while (attempts < maxAttempts) {
        attempts++;
        setRetryCount(attempts);
        setLoadingMessage(messages[attempts % messages.length]);

        await new Promise((resolve) => setTimeout(resolve, retryDelay));

        const success = await tryConnect();
        if (success) return;
      }

      // If all retries failed, still show the app (it will handle errors gracefully)
      setIsBackendReady(true);
    };

    wakeUpBackend();
  }, []);

  if (isBackendReady) {
    return <>{children}</>;
  }

  return (
    <AnimatePresence>
      <motion.div
        initial={{ opacity: 0 }}
        animate={{ opacity: 1 }}
        exit={{ opacity: 0 }}
        className="fixed inset-0 z-[9999] flex flex-col items-center justify-center bg-[var(--backgroundColor)]"
      >
        {/* Animated Paw Print Loader */}
        <div className="relative mb-8">
          <motion.div
            className="flex gap-2"
            initial={{ opacity: 0 }}
            animate={{ opacity: 1 }}
          >
            {/* Paw pads */}
            {[0, 1, 2, 3].map((index) => (
              <motion.div
                key={index}
                className="w-4 h-4 rounded-full bg-[var(--primaryColor)]"
                animate={{
                  scale: [1, 1.3, 1],
                  opacity: [0.5, 1, 0.5],
                }}
                transition={{
                  duration: 1,
                  repeat: Infinity,
                  delay: index * 0.15,
                }}
              />
            ))}
          </motion.div>

          {/* Main paw pad */}
          <motion.div
            className="w-10 h-8 rounded-full bg-[var(--primaryColor)] mt-2 mx-auto"
            animate={{
              scale: [1, 1.1, 1],
              opacity: [0.7, 1, 0.7],
            }}
            transition={{
              duration: 1.5,
              repeat: Infinity,
            }}
          />
        </div>

        {/* Logo */}
        <motion.h1
          className="text-4xl font-bold mb-4"
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ delay: 0.3 }}
        >
          Paw<span className="text-[var(--primaryColor)]">Gle</span>
        </motion.h1>

        {/* Loading message */}
        <motion.p
          key={loadingMessage}
          initial={{ opacity: 0 }}
          animate={{ opacity: 1 }}
          className="text-[var(--textColor)] text-lg mb-2"
        >
          {loadingMessage}
        </motion.p>

        {/* Progress indicator */}
        <div className="w-64 h-2 bg-[var(--background2)] rounded-full overflow-hidden mt-4">
          <motion.div
            className="h-full bg-[var(--primaryColor)] rounded-full"
            initial={{ width: "0%" }}
            animate={{ width: "100%" }}
            transition={{
              duration: 2,
              repeat: Infinity,
              ease: "easeInOut",
            }}
          />
        </div>

        {/* Info text for cold start */}
        <motion.p
          initial={{ opacity: 0 }}
          animate={{ opacity: 1 }}
          transition={{ delay: 3 }}
          className="text-[var(--primary2)] text-sm mt-6 text-center max-w-md px-4"
        >
          {retryCount > 0 && (
            <>
              Our server is waking up from sleep mode. 
              <br />
              This may take 30-60 seconds on first visit.
            </>
          )}
        </motion.p>

        {/* Retry count indicator */}
        {retryCount > 2 && (
          <motion.p
            initial={{ opacity: 0 }}
            animate={{ opacity: 1 }}
            className="text-[var(--primary2)] text-xs mt-2"
          >
            Connection attempt: {retryCount}/10
          </motion.p>
        )}
      </motion.div>
    </AnimatePresence>
  );
};

export default BackendPreloader;
