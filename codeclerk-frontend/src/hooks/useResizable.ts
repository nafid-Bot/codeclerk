"use client";

import { useCallback, useEffect, useState } from "react";

export function useResizable(minWidth: number = 320) {
  const [width, setWidth] = useState(minWidth);
  const [isResizing, setIsResizing] = useState(false);

  useEffect(() => {
    setWidth(Math.max(window.innerWidth * 0.4, minWidth));
  }, [minWidth]);

  const startResizing = useCallback(() => {
    setIsResizing(true);
  }, []);

  const stopResizing = useCallback(() => {
    setIsResizing(false);
  }, []);

  const resize = useCallback(
    (e: MouseEvent) => {
      if (isResizing) {
        const newWidth = window.innerWidth - e.clientX;
        if (newWidth >= minWidth) {
          setWidth(newWidth);
        }
      }
    },
    [isResizing, minWidth]
  );

  useEffect(() => {
    if (isResizing) {
      window.addEventListener("mousemove", resize);
      window.addEventListener("mouseup", stopResizing);
    }

    return () => {
      window.removeEventListener("mousemove", resize);
      window.removeEventListener("mouseup", stopResizing);
    };
  }, [isResizing, resize, stopResizing]);

  return { width, isResizing, startResizing };
}
