;;; Symbol tests for Scheme (Guile)
;;; Usage: guile --no-auto-compile test-symbols.scm

(use-modules (ice-9 ftw) (ice-9 textual-ports))

(load "yay-parser.scm")

(define yay-dir "../test/yay")
(define nay-dir "../test/nay")
(define scm-dir "../test/scm")
(define meh-dir "../test/meh")
(define passed 0)
(define failed 0)

(define (check ok what)
  (if ok
      (set! passed (+ passed 1))
      (begin
        (set! failed (+ failed 1))
        (display "FAIL: ")
        (display what)
        (newline))))

(define (read-file path)
  (call-with-input-file path get-string-all #:encoding "UTF-8"))

(define (has-ext? name ext) (string-suffix? ext name))

(define (symbol-file? name ext)
  (and (string-prefix? "symbol-" name) (has-ext? name ext)))

(define (without-ext name ext)
  (substring name 0 (- (string-length name) (string-length ext))))

(define (fixture->yay-value value)
  (cond
   ((and (pair? value) (eq? (car value) 'string->symbol))
    (string->symbol (cadr value)))
   ((and (pair? value) (eq? (car value) 'make-tagged))
    (make-tagged (cadr value) (fixture->yay-value (caddr value))))
   ((vector? value)
    (list->vector (map fixture->yay-value (vector->list value))))
   ((and (list? value) (or (null? value) (pair? (car value))))
    (map (lambda (pair)
           (cons (car pair) (fixture->yay-value (cdr pair))))
         value))
   (else value)))

(define (read-fixture path)
  (fixture->yay-value (call-with-input-string (read-file path) read)))

(define (refused? source name)
  (catch #t
    (lambda () (parse-yay source name) #f)
    (lambda args #t)))

(define (caught-message args)
  (let loop ((rest args))
    (cond
     ((null? rest) #f)
     ((and (list? (car rest)) (pair? (car rest)) (string? (caar rest)))
      (caar rest))
     ((and (string? (car rest)) (not (string=? (car rest) "~A")))
      (car rest))
     (else (loop (cdr rest))))))

(define (refusal-message source name)
  (catch #t
    (lambda () (parse-yay source name) #f)
    (lambda (key . args) (caught-message args))))

(define (expected-message name)
  (let* ((text (read-file (string-append nay-dir "/" name ".error")))
         (at (string-contains-at text " at ")))
    (if at (substring text 0 at) text)))

(define (test-valid-corpus)
  (let ((names (filter (lambda (name) (symbol-file? name ".yay"))
                       (scandir yay-dir))))
    (check (= (length names) 19) "all 19 symbol YAY cases discovered")
    (for-each
     (lambda (name)
       (let* ((base (without-ext name ".yay"))
              (source (read-file (string-append yay-dir "/" name)))
              (expected (read-fixture (string-append scm-dir "/" base ".scm")))
              (got (catch #t
                     (lambda () (parse-yay source name))
                     (lambda args #f))))
         (check (and got (yay-equal? got expected))
                (string-append name ": parsed as its Scheme fixture"))))
     names)))

(define (test-invalid-corpus)
  (let ((names (filter (lambda (name) (symbol-file? name ".nay"))
                       (scandir nay-dir))))
    (check (= (length names) 6) "all 6 symbol NAY cases discovered")
    (for-each
     (lambda (name)
       (let* ((base (without-ext name ".nay"))
              (got (refusal-message
                    (read-file (string-append nay-dir "/" name)) name))
              (want (expected-message base)))
         (check (and got (string=? got want))
                (string-append name ": refused with its corpus message"))))
     names)))

(define (test-meh-corpus)
  (let ((names (filter (lambda (name) (symbol-file? name ".meh"))
                       (scandir meh-dir))))
    (check (= (length names) 1) "symbol MEH case discovered")
    (for-each
     (lambda (name)
       (check (refused? (read-file (string-append meh-dir "/" name)) name)
              (string-append name ": loose spacing refused by the YAY reader")))
     names)
    (check (yay-equal? (parse-yay (read-file (string-append meh-dir "/symbol-loose-tags.yay")))
                       (list (cons "a" (make-tagged "t" (string->symbol "s")))))
           "normalized symbol MEH case parses")))

(define (test-model)
  (let ((a (parse-yay "(list)\n"))
        (b (parse-yay "(list)\n"))
        (string (parse-yay "'list'\n"))
        (tagged (parse-yay "1 (list)\n")))
    (check (symbol? a) "a symbol is a native Scheme symbol")
    (check (eq? a (string->symbol "list")) "symbols are interned")
    (check (yay-equal? a b) "symbols with the same name are equal")
    (check (and (not (yay-equal? a string)) (not (yay-equal? string a)))
           "a symbol never equals a string")
    (check (and (not (yay-equal? a tagged)) (not (yay-equal? tagged a)))
           "a symbol never equals a tagged value with the same tag")
    (check (string=? (yay->scheme-string a) "(string->symbol \"list\")")
           "a symbol prints as string->symbol")
    (check (eq? (parse-yay "(@@iterator)\n") (string->symbol "@@iterator"))
           "@@iterator has no well-known meaning")
    (check (refused? "- - (d)\n  - e\n" "bare-word-after-symbol")
           "a bare word after a nested symbol stays invalid")
    (check (refused? "- - (d)\n  - e f\n" "bare-text-after-symbol")
           "bare text after a nested symbol stays invalid")
    (check (refused? "- - 1\n  - b\n" "bare-word-after-number")
           "a later nested bare word stays invalid")))

(test-valid-corpus)
(test-invalid-corpus)
(test-meh-corpus)
(test-model)
(display "symbols: ")
(display passed)
(display " passed, ")
(display failed)
(display " failed")
(newline)
(exit (if (= failed 0) 0 1))
