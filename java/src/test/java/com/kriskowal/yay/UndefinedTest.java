package com.kriskowal.yay;

import static org.junit.jupiter.api.Assertions.*;

import org.junit.jupiter.api.Test;

class UndefinedTest {
  @Test
  void undefinedIsDistinctFromNull() {
    assertSame(Undefined.INSTANCE, Yay.parse("undefined"));
    assertNull(Yay.parse("null"));
    assertNotEquals(Undefined.INSTANCE, null);
  }

  @Test
  void constructorsRejectLoneSurrogates() {
    assertEquals("Illegal surrogate", assertThrows(IllegalArgumentException.class,
        () -> new Symbol("a\uD800b")).getMessage());
    assertEquals("Illegal surrogate", assertThrows(IllegalArgumentException.class,
        () -> new Tagged("a\uD800b", 1)).getMessage());
  }
}
