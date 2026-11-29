package com.kriskowal.yay;

import static org.junit.jupiter.api.Assertions.*;

import java.io.IOException;
import java.nio.file.Files;
import java.nio.file.Path;
import java.nio.file.Paths;
import java.util.Map;
import java.util.stream.Stream;
import org.junit.jupiter.api.DynamicTest;
import org.junit.jupiter.api.Test;
import org.junit.jupiter.api.TestFactory;

/** Symbols and the shared symbol corpus. */
class SymbolTest {

  private static final Path TEST_ROOT = Paths.get("..", "test");

  @TestFactory
  Stream<DynamicTest> testSharedCases() throws IOException {
    Path yay = TEST_ROOT.resolve("yay");
    return Files.list(yay)
        .filter(
            path -> {
              String name = path.getFileName().toString();
              return name.startsWith("symbol-") && name.endsWith(".yay");
            })
        .sorted()
        .map(
            path -> {
              String name = path.getFileName().toString().replace(".yay", "");
              return DynamicTest.dynamicTest(
                  name,
                  () -> {
                    assertTrue(FixturesGen.FIXTURES.containsKey(name), name);
                    Object actual =
                        Yay.parse(Files.readString(path), path.getFileName().toString());
                    assertTrue(
                        Tagged.valuesEqual(FixturesGen.FIXTURES.get(name), actual),
                        "Expected " + FixturesGen.FIXTURES.get(name) + ", got " + actual);
                  });
            });
  }

  @TestFactory
  Stream<DynamicTest> testSharedRefusals() throws IOException {
    Path nay = TEST_ROOT.resolve("nay");
    return Files.list(nay)
        .filter(
            path -> {
              String name = path.getFileName().toString();
              return name.startsWith("symbol-") && name.endsWith(".nay");
            })
        .sorted()
        .map(
            path -> {
              String file = path.getFileName().toString();
              Path error = path.resolveSibling(file.replace(".nay", ".error"));
              return DynamicTest.dynamicTest(
                  file,
                  () -> {
                    Yay.YayException failure =
                        assertThrows(
                            Yay.YayException.class,
                            () -> Yay.parse(Files.readString(path), file));
                    assertEquals(Files.readString(error).trim(), failure.getMessage());
                  });
            });
  }

  @Test
  void testModel() {
    Symbol list = new Symbol("list");
    Object parsed = Yay.parse("(list)");
    assertEquals("list", list.name());
    assertEquals(list, new Symbol("list"));
    assertEquals(list, parsed);
    assertEquals(parsed, Yay.parse("(list)"));
    assertEquals(list.hashCode(), new Symbol("list").hashCode());
    assertNotEquals(list, new Symbol("map"));
    assertNotEquals(parsed, Yay.parse("'list'"));
    assertNotEquals(Yay.parse("'list'"), parsed);
    assertNotEquals(parsed, Yay.parse("1 (list)"));
    assertNotEquals(Yay.parse("1 (list)"), parsed);
    assertThrows(NullPointerException.class, () -> new Symbol(null));
  }

  @Test
  void testColonInRootTagLineComment() {
    assertEquals(new Symbol("a"), Yay.parse("(a)  # note: here"));
    assertEquals(
        new Tagged("a", Map.of("key", "value")),
        Yay.parse("(a)  # note: here\nkey: 'value'"));
  }

  @Test
  void testMehCaseIsRefusedAsStrictYay() throws IOException {
    Path meh = TEST_ROOT.resolve("meh").resolve("symbol-loose-tags.loose.meh");
    assertThrows(Yay.YayException.class, () -> Yay.parse(Files.readString(meh), meh.toString()));
  }
}
