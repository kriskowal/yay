package com.kriskowal.yay;

import java.util.Objects;

/**
 * A symbol, {@code (method-name)}: a name distinguished from a string by type. Symbols are equal
 * when their names are equal, character for character; a symbol never equals its name or a tagged
 * value.
 */
public record Symbol(String name) {

  public Symbol {
    Yay.requireScalarString(Objects.requireNonNull(name, "name"));
  }
}
